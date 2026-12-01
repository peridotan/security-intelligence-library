'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const A=require('../design/shared-environment-v2.js');
const {KEY,BACKUP_KEY,TID_KEY,VID_KEY,OLD_KEYS}=A;
const row=(vendor,product='')=>({vendor,product});
const tid=(products=[],platforms=['Windows'],technologies=['PowerShell'])=>JSON.stringify({schema_version:'1.0',products,platforms,technologies});
const vid=(products=[])=>JSON.stringify(products);
const clock=()=> '2026-12-01T00:00:00.000Z';
function fixture(entries={},options={}){
  const map=new Map(Object.entries(entries));
  const storage={getItem:k=>map.has(k)?map.get(k):null,setItem:(k,v)=>{map.set(k,String(v))}};
  return {map,storage,store:A.createStore({storage,locks:null,now:clock,...options})};
}
const code=c=>e=>e instanceof A.ProfileError&&e.code===c;
async function activate(f,choice='union',custom){return f.store.migrate(f.store.preview().snapshot,choice,custom)}
test('fresh store preview is read-only; activation requires explicit choice',async()=>{
 const f=fixture();assert.equal(f.store.load(),null);const p=f.store.preview();assert.deepEqual(p.proposed,[]);assert.equal(f.map.size,0);
 await assert.rejects(f.store.migrate(p.snapshot),code('CONFIRM'));assert.equal(f.map.size,0);
 const result=await activate(f);assert.equal(result.revision,1);assert.deepEqual(result.products,[]);
});
test('TID-only preserves platforms, technologies and original product names',async()=>{
 const f=fixture({[TID_KEY]:tid([row('msft','windows'),row('Unknown','Odd_Product')])});
 const p=f.store.preview();assert.deepEqual(p.tidOnly,[row('msft','windows'),row('Unknown','Odd_Product')]);const r=await activate(f,'tid');
 assert.deepEqual(r.products,p.tid.products);assert.deepEqual(r.platforms,['Windows']);assert.deepEqual(r.technologies,['PowerShell']);
});
test('VID-only keeps original matching keys and all products',async()=>{
 const f=fixture({[VID_KEY]:vid([row('vmware','esxi'),row('Unknown')])});assert.deepEqual((await activate(f,'vid')).products,[row('vmware','esxi'),row('Unknown')]);
});
test('older watchlists merge only when v0.9 absent; explicit empty authoritative',async()=>{
 const f=fixture({[OLD_KEYS[0]]:vid([row('A','x')]),[OLD_KEYS[1]]:vid([row('a','X'),row('B')])});assert.deepEqual(f.store.preview().vid,[row('A','x'),row('B')]);
 f.map.set(VID_KEY,'[]');assert.deepEqual(f.store.preview().vid,[]);assert.deepEqual(f.store.preview().vidSource,[VID_KEY]);
});
test('identical and divergent product sets are visible, no automatic union',async()=>{
 const f=fixture({[TID_KEY]:tid([row('A','x')]),[VID_KEY]:vid([row('a','X')])});assert.equal(f.store.preview().divergent,false);
 f.map.set(VID_KEY,vid([row('B','y')]));const p=f.store.preview();assert.equal(p.divergent,true);assert.deepEqual(p.tidOnly,[row('A','x')]);assert.deepEqual(p.vidOnly,[row('B','y')]);assert.equal(f.store.load(),null);
 assert.deepEqual((await activate(f,'vid')).products,[row('B','y')]);
});
test('explicit union retains vendor-wide and specific; case duplicates only',async()=>{
 const f=fixture({[TID_KEY]:tid([row('A','x'),row('msft','Windows')]),[VID_KEY]:vid([row('a'),row('a','X'),row('Microsoft','Windows'),row('A','x-y'),row('A','x_y')])});
 const p=f.store.preview();assert.deepEqual(p.vendorWideOverlap,[row('A','x'),row('A','x-y'),row('A','x_y')]);assert.equal((await activate(f)).products.length,6);
});
test('edited selection and exact matching delta; no fuzzy/alias inference',async()=>{
 const before=[row('A','x')],after=[row('A'),row('B','z')];
 const data=[{id:'one',pairs:[row('a','X')]},{id:'two',pairs:[row('A','y')]},{id:'three',pairs:[row('B','Z')]},{id:'four',pairs:[row('B','z_')]}];
 assert.deepEqual(A.compareMatches(before,after,data),{added:['two','three'],removed:[],before:1,after:3});
 assert.equal(A.matchesProduct([row('msft','Windows')],'Microsoft','Windows'),false);
 const f=fixture({[TID_KEY]:tid(before),[VID_KEY]:vid(after)});assert.deepEqual((await activate(f,'custom',[row('B','z')])).products,[row('B','z')]);
});
test('preview cancellation and stale preview do not mutate existing bytes',async()=>{
 const f=fixture({[VID_KEY]:vid([row('A')])});const p=f.store.preview();assert.deepEqual([...f.map],[[VID_KEY,vid([row('A')])]]);
 f.map.set(VID_KEY,vid([row('B')]));await assert.rejects(f.store.migrate(p.snapshot,'union'),code('STALE'));assert.equal(f.map.has(KEY),false);assert.equal(f.map.has(BACKUP_KEY),false);
});
test('backup exact raw, idempotence, delete and empty never resurrect legacy',async()=>{
 const raw='[ {"vendor":"A","product":""} ]';const f=fixture({[VID_KEY]:raw});const r=await activate(f);
 assert.equal(JSON.parse(f.map.get(BACKUP_KEY)).sources[VID_KEY],raw);assert.equal(f.map.get(VID_KEY),raw);
 const next=await f.store.clear('all',r.revision,true);assert.equal(next.revision,2);assert.deepEqual(next.products,[]);assert.deepEqual(f.store.load(),next);
 assert.throws(()=>f.store.preview(),code('ACTIVE'));await assert.rejects(f.store.migrate({},'union'),code('ACTIVE'));
});
test('products-only clear preserves TID other fields; explicit confirmation required',async()=>{
 const f=fixture({[TID_KEY]:tid([row('A')])});const r=await activate(f);
 await assert.rejects(f.store.clear('products',r.revision,false),code('CONFIRM'));const next=await f.store.clear('products',r.revision,true);assert.deepEqual(next.platforms,r.platforms);assert.deepEqual(next.technologies,r.technologies);assert.deepEqual(next.products,[]);
});
test('corrupt legacy, bad schema, malformed rows fail without overwriting',()=>{
 for(const entries of [{[TID_KEY]:'{'},{[TID_KEY]:JSON.stringify({schema_version:'99'})},{[VID_KEY]:'null'},{[VID_KEY]:vid([row('')])},{[VID_KEY]:vid([{vendor:'A',product:42}])}]){
  const f=fixture(entries);assert.throws(()=>f.store.preview(),A.ProfileError);assert.deepEqual(Object.fromEntries(f.map),entries);
 }
});
test('corrupt/unknown existing v2 blocks legacy fallback',()=>{
 for(const raw of ['{',JSON.stringify({schema_version:'3.0'}),JSON.stringify({schema_version:'2.0',revision:0})]){
 const f=fixture({[KEY]:raw,[VID_KEY]:vid([row('A')])});assert.throws(()=>f.store.load(),A.ProfileError);assert.throws(()=>f.store.preview(),A.ProfileError);assert.equal(f.map.get(KEY),raw);
 }
});
test('read blocked, quota errors, failed activation preserve legacy',async()=>{
 const f=fixture({[VID_KEY]:vid([row('A')])});
 const blocked=A.createStore({storage:{getItem(){throw Error('blocked')}},locks:null});assert.throws(()=>blocked.load(),code('STORAGE'));
 const p=f.store.preview();f.storage.setItem=(k,v)=>{if(k===KEY)throw Error('quota');f.map.set(k,v)};
 await assert.rejects(f.store.migrate(p.snapshot,'vid'),code('STORAGE'));assert.equal(f.map.has(KEY),false);assert.equal(f.map.get(VID_KEY),vid([row('A')]));assert.ok(f.map.has(BACKUP_KEY));
});
test('stale editor save rejected, exact revision increments and valid readback',async()=>{
 const f=fixture();const r=await activate(f);const next=await f.store.save({...r,products:[row('A')]},r.revision);assert.equal(next.revision,2);
 await assert.rejects(f.store.save({...r,products:[row('B')]},r.revision),code('STALE'));assert.deepEqual(f.store.load().products,[row('A')]);
});
test('exclusive Web Locks and concurrent writers: only one expected revision wins',async()=>{
 let chain=Promise.resolve(),calls=0;
 const locks={request:(key,opts,fn)=>{assert.equal(key,KEY);assert.equal(opts.mode,'exclusive');calls++;const p=chain.then(fn);chain=p.catch(()=>{});return p}};
 const f=fixture({}, {locks});assert.equal(f.store.hasWebLocks,true);const r=await activate(f);
 const outcomes=await Promise.allSettled([f.store.save({...r,products:[row('A')]},1),f.store.save({...r,products:[row('B')]},1)]);
 assert.equal(outcomes.filter(x=>x.status==='fulfilled').length,1);assert.equal(outcomes.find(x=>x.status==='rejected').reason.code,'STALE');assert.equal(calls,3);
});
test('storage/visibility subscription cleans up and never imports',()=>{
 const listeners=new Map(),docListeners=new Map();
 const win={addEventListener:(k,fn)=>listeners.set(k,fn),removeEventListener:k=>listeners.delete(k),document:{visibilityState:'visible',addEventListener:(k,fn)=>docListeners.set(k,fn),removeEventListener:k=>docListeners.delete(k)}};
 const f=fixture();let count=0;const unsub=f.store.subscribe(()=>count++,win);
 listeners.get('storage')({key:'other'});listeners.get('storage')({key:KEY});listeners.get('storage')({key:VID_KEY});docListeners.get('visibilitychange')();assert.equal(count,3);assert.equal(f.map.size,0);unsub();assert.equal(listeners.size+docListeners.size,0);
});
test('local export includes exact raw sources, no implicit write',()=>{
 const f=fixture({[VID_KEY]:'[]'});const exp=f.store.exportRaw();assert.equal(exp[VID_KEY],'[]');assert.equal(exp[KEY],null);assert.equal(f.map.size,1);
});
