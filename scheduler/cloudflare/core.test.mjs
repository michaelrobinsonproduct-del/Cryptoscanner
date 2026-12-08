import test from "node:test";
import assert from "node:assert/strict";
import {tick,verified,WRITER} from "./core.mjs";
const now=Date.parse("2026-11-17T01:34:00Z"), source="a".repeat(40), sum="b".repeat(64);
function rig(overrides={}) {
  const data=new Map(),calls=[];
  const store={get:async k=>data.get(k),put:async(k,v)=>data.set(k,v)};
  const api=async(path,body)=>{
    calls.push([path,body]);
    if(overrides[path]) return overrides[path](body);
    if(path.includes("/runs?")) return {total_count:0,workflow_runs:[]};
    if(path.startsWith("contents/")) return {as_of:new Date(now-601000).toISOString()};
    if(path==="git/ref/heads/main") return {object:{sha:source}};
    if(path.endsWith("/dispatches")) return {workflow_run_id:123};
    throw Error(path);
  };
  const go=(extra={})=>tick({api,store,now,scheduled:now,enabled:true,...extra});
  return {data,calls,go};
}
test("stopped and expired do not call GitHub",async()=>{
 const r=rig();assert.equal((await r.go({enabled:false})).status,"STOPPED");
 assert.equal((await r.go({scheduled:now-181000})).status,"EXPIRED_SLOT");assert.equal(r.calls.length,0);
});
test("exact single dispatch and durable ID",async()=>{
 const r=rig();const v=await r.go();assert.equal(v.runId,123);
 assert.equal(r.data.get("attempt").runId,123);
 assert.equal(r.calls.length,1); // POST is the first and only network request on a new slot
 assert.deepEqual(r.calls.at(-1)[1],{ref:"main",inputs:{scheduler_request_id:String(Math.floor(now/300000)*300000)}});
});

test("lost response remains durable; no second dispatch",async()=>{
 const path="actions/workflows/"+WRITER+"/dispatches";
 const r=rig({[path]:()=>{throw Error("lost response")}});
 await assert.rejects(r.go(),/lost response/);assert.equal(r.data.get("attempt").runId,null);
 assert.equal((await r.go()).status,"AMBIGUOUS_STOP");
 assert.equal(r.calls.filter(x=>x[1]).length,1);
});

test("exact published receipt with both scanners and quote times",()=>{
 const t=new Date(now-1000).toISOString(), c={symbol:"ABC/USD",quote_observed_at:t}, ranking={symbol:"ABC/USD",rank:1,score:40};
 const run={id:123,head_sha:source,head_branch:"main",path:".github/workflows/"+WRITER,status:"completed",conclusion:"success"};
 const report={run_id:"123",source_sha:source,status:"SUCCESS_PAPER_ONLY",remote_readback_verified:true,buy_approved:false,production_applied:false,ledger_generation:1,ledger_sha256:sum,as_of:t,max_client_quote_age_seconds:1,candidates:[c],rankings:{baseline:[ranking],challenger:[ranking]},independent_legacy_evidence:{independent_execution:true,execution_location:"SAME_WRITER_JOB",buy_approved:false,production_applied:false,trade_executed:false,run_id:"123",trigger_paper_run_id:"123",source_sha:source,as_of:t,candidates:[c]},dual_scanner_report:{writer_run_id:"123",legacy_run_id:"123",ledger_sha256:sum,baseline_rankings:[ranking],challenger_watch:[c],legacy_watch:[c]}};
 assert.equal(verified(report,run,now),true);
 assert.equal(verified({...report,run_id:"124"},run,now),false);
 assert.equal(verified(report,run,now+601000),false);
 assert.equal(verified({...report,candidates:[{quote_observed_at:"bad"}]},run,now),false);
 assert.equal(verified({...report,rankings:{baseline:[{symbol:"OTHER/USD"}],challenger:[ranking]}},run,now),false);
});

test("explicit rejection releases only the later slot, never retries current slot",async()=>{
 const path="actions/workflows/"+WRITER+"/dispatches";
 let n=0;
 const r=rig({[path]:()=>{if(++n===1)throw Error("GITHUB_HTTP_422");return {workflow_run_id:124}}});
 const first=await r.go();
 assert.equal(first.status,"DISPATCH_REJECTED");
 assert.equal(first.error,"GITHUB_HTTP_422");
 assert.equal(r.data.get("attempt").terminal,true);
 assert.equal((await r.go()).status,"SLOT_ALREADY_ATTEMPTED");
 assert.equal((await r.go({now:now+300000,scheduled:now+300000})).runId,124);
 assert.equal(n,2);
});
test("server error stays ambiguous and never blindly redispatches",async()=>{
 const path="actions/workflows/"+WRITER+"/dispatches";
 const r=rig({[path]:()=>{throw Error("GITHUB_HTTP_502")}});
 await assert.rejects(r.go(),/GITHUB_HTTP_502/);
 assert.equal((await r.go()).status,"AMBIGUOUS_STOP");
 assert.equal(r.calls.filter(x=>x[1]).length,1);
});

import {github,REQUEST_TIMEOUT_MS} from "./github.mjs";
test("GitHub transport allows slow responses within 25 seconds and logs safe stage",async()=>{
 const logs=[];let timeout;let elapsed=0;
 const api=github({GITHUB_TOKEN:"test-secret"},{log:x=>logs.push(JSON.parse(x)),clock:()=>elapsed,
 timeoutSignal:ms=>{timeout=ms;return {aborted:false}},fetcher:async(url,options)=>{
  elapsed=8034;assert.equal(options.method,"GET");
  return {ok:true,status:200,json:async()=>({total_count:0,workflow_runs:[]})};
 }});
 await api("actions/workflows/"+WRITER+"/runs?branch=main&status=queued&per_page=1");
 assert.equal(timeout,25000);assert.equal(REQUEST_TIMEOUT_MS,25000);
 assert.deepEqual(logs.map(x=>x.status),["GITHUB_REQUEST_STARTED","GITHUB_REQUEST_OK"]);
 assert.equal(logs[1].stage,"WRITER_ACTIVE_QUEUED");assert.equal(logs[1].elapsed_ms,8034);
 assert.equal(JSON.stringify(logs).includes("test-secret"),false);
});
test("GitHub timeout is identified, POST is never replayed, secrets omitted",async()=>{
 const logs=[];let n=0;
 const api=github({GITHUB_TOKEN:"test-secret"},{log:x=>logs.push(JSON.parse(x)),
 timeoutSignal:()=>({aborted:true}),fetcher:async()=>{n++;throw Error("test-secret")}});
 await assert.rejects(api("actions/workflows/"+WRITER+"/dispatches",{ref:"main"}),/GITHUB_REQUEST_TIMEOUT/);
 assert.equal(n,1);assert.equal(logs.at(-1).stage,"DISPATCH");
 assert.equal(JSON.stringify(logs).includes("test-secret"),false);
});
test("explicit HTTP status is preserved for core rejection handling",async()=>{
 const api=github({GITHUB_TOKEN:"test-secret"},{log:()=>{},timeoutSignal:()=>({aborted:false}),
 fetcher:async()=>({ok:false,status:422})});
 await assert.rejects(api("actions/workflows/"+WRITER+"/dispatches",{ref:"main"}),/GITHUB_HTTP_422/);
});



test("accepted Cloudflare writer prevents duplicate request while active",async()=>{
 const r=rig({"actions/runs/123":()=>({status:"in_progress"})});
 await r.go();
 assert.equal((await r.go({now:now+300000,scheduled:now+300000})).status,"WRITER_ACTIVE");
 assert.equal(r.calls.filter(x=>x[1]).length,1);
});
test("exact terminal run derives source from GitHub; receipt read failure cannot lock later slots",async()=>{
 const slot=String(Math.floor(now/300000)*300000);
 const r=rig({"actions/runs/123":()=>({id:123,head_sha:source,head_branch:"main",path:".github/workflows/"+WRITER,status:"completed",conclusion:"success",event:"workflow_dispatch",display_title:"paper-api-"+slot}),
 "contents/verified-results/results.json?ref=paper-proof-ledger":()=>{throw Error("GITHUB_REQUEST_TIMEOUT")}});
 await r.go();
 await assert.rejects(r.go({now:now+300000,scheduled:now+300000}),/GITHUB_REQUEST_TIMEOUT/);
 assert.equal(r.data.get("attempt").terminal,true);
 assert.equal(r.data.get("attempt").source,source);
 assert.equal((await r.go({now:now+600000,scheduled:now+600000})).status,"DISPATCH_ACCEPTED");
});
test("legacy unresolved durable intent is preserved, never erased during migration",async()=>{
 const r=rig();
 r.data.set("attempt",{slot:"old",source,terminal:false,runId:null});
 assert.equal((await r.go()).status,"AMBIGUOUS_STOP");
 assert.equal(r.calls.filter(x=>x[1]).length,0);
});

import {scheduled as scheduledHandler} from "./scheduled.mjs";
test("scheduled handler awaits a Cloudflare-style thenable with no native catch method",async()=>{
 let resolve,called=0,finished=false;
 const pending=new Promise(r=>{resolve=r});
 const env={ENABLED:"true",GITHUB_TOKEN:"test-secret",SCHEDULER:{
  idFromName:name=>{assert.equal(name,"single-writer-scheduler");return name},
  get:()=>({run:at=>{called++;assert.equal(at,now);return {then:(ok,no)=>pending.then(ok,no)}}})
 }};
 const task=scheduledHandler({scheduledTime:now},env).then(result=>{finished=true;return result});
 await Promise.resolve();
 assert.equal(called,1);assert.equal(finished,false);
 resolve({status:"DISPATCH_ACCEPTED",runId:123});
 assert.deepEqual(await task,{status:"DISPATCH_ACCEPTED",runId:123});
 assert.equal(finished,true);
});
test("scheduled handler observes errors from RPC thenable without making another request",async()=>{
 let called=0;
 const env={ENABLED:"true",GITHUB_TOKEN:"test-secret",SCHEDULER:{
  idFromName:name=>name,get:()=>({run:()=>{called++;return {then:(ok,no)=>no(Error("GITHUB_REQUEST_TIMEOUT"))}}})
 }};
 await assert.rejects(scheduledHandler({scheduledTime:now},env),/GITHUB_REQUEST_TIMEOUT/);
 assert.equal(called,1);
});
test("actual HTTP Request matches the documented GitHub dispatch wire contract",async()=>{
 const slot=String(Math.floor(now/300000)*300000);
 const api=github({GITHUB_TOKEN:"test-secret"},{log:()=>{},fetcher:async(url,options)=>{
  const request=new Request(url,options);
  assert.equal(request.url,"https://api.github.com/repos/michaelrobinsonproduct-del/Cryptoscanner/actions/workflows/paper-pipeline.yml/dispatches");
  assert.equal(request.method,"POST");
  assert.equal(request.redirect,"manual");
  assert.equal(request.headers.get("authorization"),"Bearer test-secret");
  assert.equal(request.headers.get("accept"),"application/vnd.github+json");
  assert.equal(request.headers.get("content-type"),"application/json");
  assert.equal(request.headers.get("x-github-api-version"),"2026-03-10");
  assert.equal(request.headers.get("user-agent"),"cryptoscanner-independent-scheduler");
  assert.deepEqual(await request.json(),{ref:"main",inputs:{scheduler_request_id:slot}});
  return new Response(JSON.stringify({workflow_run_id:123,run_url:"https://api.github.com/repos/example/example/actions/runs/123",html_url:"https://github.com/example/example/actions/runs/123"}),{status:200,headers:{"content-type":"application/json"}});
 }});
 const result=await api("actions/workflows/"+WRITER+"/dispatches",{ref:"main",inputs:{scheduler_request_id:slot}});
 assert.equal(result.workflow_run_id,123);
});

test("old uncertain dispatch is retired only after complete exact-slot history; next slot resumes",async()=>{
 const r=rig();
 const old=String(Math.floor((now-3600000)/300000)*300000);
 r.data.set("attempt",{slot:old,source,terminal:false,runId:null});
 const result=await r.go();
 assert.equal(result.status,"AMBIGUOUS_RETIRED");
 assert.equal(result.slot,old);
 assert.equal(r.calls.filter(x=>x[1]).length,0);
 assert.ok(r.calls[0][0].includes("created="+encodeURIComponent(new Date(Number(old)).toISOString()+".."+new Date(now).toISOString())));
 assert.equal(r.data.get("retired:"+old).outcome,"NO_CORRELATED_RUN_AFTER_GRACE");
 assert.equal(r.data.get("attempt").terminal,true);
 assert.equal((await r.go({now:now+300000,scheduled:now+300000})).status,"DISPATCH_ACCEPTED");
 assert.equal(r.calls.filter(x=>x[1]).length,1);
 assert.notEqual(r.calls.at(-1)[1].inputs.scheduler_request_id,old);
});
test("incomplete history, active writer, or duplicate exact correlation never releases intent",async()=>{
 const old=String(Math.floor((now-3600000)/300000)*300000);
 const path="actions/workflows/"+WRITER+"/runs?branch=main&created="+encodeURIComponent(new Date(Number(old)).toISOString()+".."+new Date(now).toISOString())+"&per_page=100&page=1";
 const row={id:1,head_branch:"main",display_title:"other",event:"schedule",created_at:new Date(now-1000).toISOString(),status:"in_progress"};
 for(const payload of [{total_count:1,workflow_runs:[]},{total_count:1000,workflow_runs:[]},{total_count:1,workflow_runs:[row]},{total_count:2,workflow_runs:[{...row,display_title:"paper-api-"+old,event:"workflow_dispatch"},{...row,id:2,display_title:"paper-api-"+old,event:"workflow_dispatch"}]}]){
  const r=rig({[path]:()=>payload});
  r.data.set("attempt",{slot:old,source,terminal:false,runId:null});
  assert.match((await r.go()).status,/^AMBIGUOUS_(STOP|HISTORY_INCOMPLETE)$/);
  assert.equal(r.data.get("attempt").terminal,false);
  assert.equal(r.calls.filter(x=>x[1]).length,0);
 }
});
test("old intent with a correlated run is tracked, not retired",async()=>{
 const old=String(Math.floor((now-3600000)/300000)*300000);
 const path="actions/workflows/"+WRITER+"/runs?branch=main&created="+encodeURIComponent(new Date(Number(old)).toISOString()+".."+new Date(now).toISOString())+"&per_page=100&page=1";
 const row={id:222,head_branch:"main",display_title:"paper-api-"+old,event:"workflow_dispatch",created_at:new Date(now-1000).toISOString(),status:"queued"};
 const r=rig({[path]:()=>({total_count:1,workflow_runs:[row]}),"actions/runs/222":()=>row});
 r.data.set("attempt",{slot:old,source,terminal:false,runId:null});
 assert.equal((await r.go()).status,"WRITER_ACTIVE");
 assert.equal(r.data.get("attempt").runId,222);
 assert.equal(r.calls.filter(x=>x[1]).length,0);
});

test("Cloudflare-compatible redirect mode allows history GET and never follows authenticated redirect",async()=>{
 let calls=0;
 const api=github({GITHUB_TOKEN:"test-secret"},{log:()=>{},fetcher:async(url,options)=>{
  calls++;
  assert.equal(options.redirect,"manual");
  assert.equal(options.method,"GET");
  assert.equal(options.body,undefined);
  return new Response(null,{status:302,headers:{Location:"https://example.invalid/never-follow"}});
 }});
 await assert.rejects(api("actions/workflows/"+WRITER+"/runs?branch=main"),/GITHUB_HTTP_302/);
 assert.equal(calls,1);
});

test("superseded untouched jobless queue releases only the next slot",async()=>{
 const old=String(Math.floor((now-3600000)/300000)*300000),t=new Date(Number(old)).toISOString(),a=new Date(now-120000).toISOString();
 const queued={id:123,status:'queued',conclusion:null,head_branch:'main',path:'.github/workflows/'+WRITER,head_sha:source,created_at:t,updated_at:t};
 const anchor={id:456,status:'completed',conclusion:'success',head_branch:'main',path:'.github/workflows/'+WRITER,head_sha:source,created_at:a};
 const report={schema:2,run_id:'456',status:'SUCCESS_PAPER_ONLY',publication_mode:'ATOMIC_LEDGER_RESULTS',remote_readback_verified:true,production_applied:false,buy_approved:false,ledger_generation:9,source_sha:source,ledger_sha256:sum,as_of:a,dual_scanner_report:{status:'TWO_INDEPENDENT_SOURCES_VERIFIED',legacy_execution_location:'SAME_WRITER_JOB',writer_run_id:'456',legacy_run_id:'456',source_sha:source,ledger_generation:9,ledger_sha256:sum,paper_only:true,production_applied:false,buy_approved:false},independent_legacy_evidence:{run_id:'456',trigger_paper_run_id:'456',source_sha:source,independent_execution:true,trade_executed:false,production_applied:false,buy_approved:false}};
 const base={'actions/runs/123':()=>queued,'actions/runs/456':()=>anchor,'contents/verified-results/results.json?ref=paper-proof-ledger':()=>report};
 const history='actions/workflows/'+WRITER+'/runs?branch=main&created='+encodeURIComponent(new Date(Number(old)).toISOString()+'..'+new Date(now).toISOString())+'&per_page=100&page=1';
 for(const known of [true,false])for(const count of [0,1]){
   const r=rig({...base,[history]:()=>({total_count:1,workflow_runs:[{...queued,display_title:'generic',event:'workflow_dispatch'}]}),'actions/runs/123/jobs?per_page=100':()=>({total_count:count,jobs:count?[{id:999}]:[]})});
   r.data.set('attempt',{slot:old,source:null,terminal:false,runId:known?123:null});
   const result=await r.go();assert.equal(r.data.get('attempt').terminal,count===0);
   assert.equal(result.status,count===0?(known?'SUPERSEDED_EMPTY_QUEUE':'AMBIGUOUS_RETIRED'):(known?'WRITER_ACTIVE':'AMBIGUOUS_STOP'));
   assert.equal(r.calls.filter(x=>x[1]).length,0);
   if(count===0)assert.equal((await r.go({now:now+300000,scheduled:now+300000})).status,'DISPATCH_ACCEPTED');
 }
});
