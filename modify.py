from pathlib import Path
import re
p=Path('/mnt/data/v6work')
js=(p/'app.js').read_text()
# Replace question block
start=js.index('const QUESTIONS = [')
end=js.index('];', start)+2
new=r'''const QUESTIONS = [
  {q:'إيه أكتر حاجة بتحب تعملها؟', opts:['أحل مشكلة أو لغز','أعمل حاجة شكلها حلو ومختلف','أفهم الأرقام وأطلع منها نتيجة','أتكلم وأتعامل مع الناس','أنظم حاجة وأخليها تمشي كويس']},
  {q:'لما يكون قدامك وقت فاضي، إيه اللي ممكن تستمتع بيه أكتر؟', opts:['ألعاب أو تحديات تفكير','رسم أو تصوير أو تصميم','قراءة ومقارنة معلومات','خروج وكلام مع أصحابك','ترتيب خطط أو تنظيم حاجة']},
  {q:'لو هتعمل مشروع جديد، إيه أكتر جزء هيشدك؟', opts:['حل الجزء الصعب','اختيار الشكل والألوان','فهم النتائج والأرقام','فهم الناس واحتياجاتهم','تحديد المهام والوقت']},
  {q:'لما حاجة متشتغلش من أول مرة، بتعمل إيه غالبًا؟', opts:['أجرب وأدور على السبب','أجرب طريقة جديدة','أقارن المعلومات وأحللها','أسأل حد وأناقش الموضوع','أقسم المشكلة لخطوات']},
  {q:'إيه أكتر حاجة بتحب الناس تقولها عنك؟', opts:['بيعرف يحل المشاكل','عنده أفكار حلوة','بيفهم التفاصيل','بيعرف يتعامل مع الناس','منظم ويمكن الاعتماد عليه']},
  {q:'لو اتعلمت حاجة جديدة، إيه الطريقة اللي تفضلها؟', opts:['أجرب بإيدي','أشوف مثال وأقلده','أقرأ وأفهم الأول','أتعلم مع حد أو أسأله','أمشي بخطة خطوة بخطوة']},
  {q:'في شغل الفريق، إيه الدور اللي ترتاح له أكتر؟', opts:['أحل المشاكل اللي تظهر','أقترح أفكار وشكل جديد','أراجع المعلومات والنتائج','أتواصل مع الناس','أنظم الشغل وأتابع المهام']},
  {q:'إيه نوع الإنجاز اللي يفرحك أكتر؟', opts:['إني أحل حاجة كانت صعبة','إني أطلع حاجة جميلة ومميزة','إني أوصل لاستنتاج مهم','إني أساعد شخص أو أقنعه','إني أخلص خطة كاملة بنجاح']},
  {q:'لو عندك مشكلة ومفيش حد حواليك يساعدك، إيه أول حاجة تعملها؟', opts:['أجرب أفهمها وأحلها بنفسي','أفكر في فكرة مختلفة','أجمع معلومات عنها','أدور على شخص ممكن يفيدني','أكتب الخطوات وأبدأ واحدة واحدة']},
  {q:'أنهي وصف أقرب ليك؟', opts:['بحب التحديات وحل المشاكل','بحب الإبداع والتجديد','بحب الفهم والتحليل','بحب الناس والتواصل','بحب التنظيم وتحقيق الأهداف']}
];'''
js=js[:start]+new+js[end:]
# Replace fixed matches declaration
m=re.search(r"const RESULT_MATCHES = \[.*?\];", js, re.S)
if m:
    js=js[:m.start()]+"const RESULT_MATCHES = []; // Calculated dynamically from the user's answers\n"+js[m.end():]
# Replace assessment functions through before career details
s=js.index('/* =============== ASSESSMENT LOGIC =============== */')
e=js.index('/* =============== CAREER DETAILS =============== */')
logic=r'''/* =============== ASSESSMENT LOGIC =============== */
const TRAITS = ['logic','creative','analytical','people','organizing','curious','handsOn','empathy','leadership'];
const OPTION_TRAITS = [
  ['logic','handsOn'], ['creative','curious'], ['analytical','curious'], ['people','empathy'], ['organizing','leadership']
];
const CAREER_TRAITS = {
  swe:{logic:1.0,creative:.25,analytical:.75,people:.15,organizing:.35,curious:.7,handsOn:.65,empathy:.15,leadership:.15},
  cyber:{logic:.9,creative:.1,analytical:.8,people:.1,organizing:.35,curious:.95,handsOn:.65,empathy:.1,leadership:.1},
  data:{logic:.55,creative:.15,analytical:1.0,people:.25,organizing:.55,curious:.7,handsOn:.2,empathy:.2,leadership:.15},
  ux:{logic:.2,creative:1.0,analytical:.45,people:.75,organizing:.35,curious:.65,handsOn:.35,empathy:.85,leadership:.2},
  net:{logic:.85,creative:.1,analytical:.65,people:.2,organizing:.6,curious:.65,handsOn:.9,empathy:.1,leadership:.2},
  mkt:{logic:.2,creative:.75,analytical:.45,people:.9,organizing:.45,curious:.7,handsOn:.15,empathy:.7,leadership:.5},
  gd:{logic:.1,creative:1.0,analytical:.2,people:.35,organizing:.35,curious:.55,handsOn:.65,empathy:.35,leadership:.15},
  pm:{logic:.4,creative:.3,analytical:.5,people:.85,organizing:1.0,curious:.45,handsOn:.2,empathy:.65,leadership:.9},
  fe:{logic:.75,creative:.6,analytical:.45,people:.25,organizing:.35,curious:.7,handsOn:.65,empathy:.2,leadership:.15},
  be:{logic:.9,creative:.2,analytical:.75,people:.15,organizing:.55,curious:.75,handsOn:.6,empathy:.15,leadership:.2}
};
const TRAIT_LABELS = {
  logic:'حل المشاكل', creative:'الإبداع', analytical:'التحليل', people:'التواصل', organizing:'التنظيم',
  curious:'حب الاستكشاف', handsOn:'التطبيق العملي', empathy:'فهم الناس', leadership:'القيادة'
};
let currentQ = 0;
let answers = [];
function startAssessment(){ currentQ=0; answers=[]; go('assess'); renderQuestion(); }
function renderQuestion(){
  const total=QUESTIONS.length, item=QUESTIONS[currentQ];
  document.getElementById('q-counter').textContent=`السؤال ${currentQ+1} من ${total}`;
  const pct=Math.round(((currentQ+1)/total)*100);
  document.getElementById('q-percent').textContent=pct+'%';
  document.getElementById('q-progress').style.width=pct+'%';
  document.getElementById('q-text').textContent=item.q;
  const letters=['A','B','C','D','E'];
  document.getElementById('q-opts').innerHTML=item.opts.map((o,i)=>`<div class="opt ${answers[currentQ]===i?'selected':''}" onclick="selectOption(${i})"><span class="letter">${letters[i]}</span> ${o}</div>`).join('');
  document.getElementById('q-back').style.visibility=currentQ===0?'hidden':'visible';
}
function selectOption(i){
  answers[currentQ]=i; renderQuestion();
  setTimeout(()=>{ if(currentQ<QUESTIONS.length-1){currentQ++;renderQuestion();}else finishAssessment(); },350);
}
function prevQuestion(){if(currentQ>0){currentQ--;renderQuestion();}}
function calculateAssessment(){
  const traitScores=Object.fromEntries(TRAITS.map(t=>[t,0]));
  answers.forEach((answer,q)=>{
    const traits=OPTION_TRAITS[answer]||[];
    traits.forEach((t,idx)=>{traitScores[t]+=(idx===0?1:.65);});
  });
  const maxTrait=Math.max(...Object.values(traitScores),1);
  const careerScores=CAREERS.map(c=>{
    const weights=CAREER_TRAITS[c.id]||{};
    let score=0, max=0;
    TRAITS.forEach(t=>{const w=weights[t]||0; score+=traitScores[t]*w; max+=maxTrait*w;});
    return {id:c.id, raw: max?score/max:0};
  }).sort((a,b)=>b.raw-a.raw);
  const top=careerScores.slice(0,4);
  const maxTop=top[0]?.raw||1;
  return {traitScores, matches:top.map((x,i)=>({id:x.id,pct:Math.max(58,Math.min(97,Math.round((x.raw/maxTop)*100-(i*3))))}))};
}
function getDynamicProfile(traitScores){
  const sorted=TRAITS.slice().sort((a,b)=>traitScores[b]-traitScores[a]);
  const strengths=sorted.slice(0,4).map(t=>TRAIT_LABELS[t]);
  const growth=sorted.slice(-3).reverse().map(t=>TRAIT_LABELS[t]);
  const top=sorted[0];
  const desc={logic:'بتحب تفهم المشكلة وتوصل للحل خطوة خطوة.',creative:'عندك ميل واضح للأفكار الجديدة وتحويلها لحاجة مختلفة.',analytical:'بتحب تفهم التفاصيل وتقارن المعلومات قبل ما تقرر.',people:'مرتاح في التعامل مع الناس وفهم احتياجاتهم.',organizing:'بتحب ترتيب الأمور وتحويلها لخطوات واضحة.',curious:'فضولي وبتحب تكتشف حاجات جديدة وتجربها.',handsOn:'بتتعلم أحسن لما تجرب بإيدك وتشوف النتيجة.',empathy:'عندك اهتمام واضح بالناس واحتياجاتهم.',leadership:'بتحب تحمل المسؤولية وتحرك الفريق ناحية هدف واضح.'}[top]||'عندك مزيج من أكتر من ميول، وده طبيعي جدًا في بداية اكتشاف الطريق.';
  return {strengths,growth,title:'النتيجة حسب ميولك',desc};
}
function finishAssessment(){renderResults();go('results');}
function renderResults(){
  const result=calculateAssessment();
  const profile=getDynamicProfile(result.traitScores);
  document.getElementById('match-grid').innerHTML=result.matches.map(m=>{
    const c=CAREERS.find(x=>x.id===m.id); return `<div class="match-row" onclick="openCareerDetail('${c.id}')" style="cursor:pointer;"><div class="m-icon" style="background:${c.color}">${c.icon}</div><div class="m-info"><b>${c.name} — ${m.pct}%</b><div class="match-bar"><span style="width:${m.pct}%"></span></div></div><div class="match-pct">${m.pct}%</div></div>`;
  }).join('');
  document.getElementById('persona-title').textContent=profile.title;
  document.getElementById('persona-desc').textContent=profile.desc;
  document.querySelector('.strengths-wrap .strength-box:first-child > div').innerHTML=profile.strengths.map(x=>`<span class="tag-pill">${x}</span>`).join('');
  document.querySelector('.strengths-wrap .strength-box:nth-child(2) > div').innerHTML=profile.growth.map(x=>`<span class="tag-pill">${x}</span>`).join('');
  const best=result.matches[0]?.id;
  const btn=document.getElementById('results-roadmap-btn');
  if(btn){btn.onclick=()=>best?openCareerRoadmap(best):openSelectedRoadmap();}
  if(best){selectedCareerId=best;localStorage.setItem('selectedCareerId',best);updateSelectedCareerUI();}
}

'''
js=js[:s]+logic+js[e:]
(p/'app.js').write_text(js)

html=(p/'index.html').read_text()
html=html.replace('هنسألك 8 أسئلة بسيطة عن طريقة تفكيرك واهتماماتك. مفيش إجابة صح أو غلط — بس جاوب على طبيعتك عشان النتيجة تبقى دقيقة.','هنسألك 10 أسئلة بسيطة جدًا عن شخصيتك واهتماماتك. مش محتاج تكون متخصص ولا تعرف أسماء مجالات أو أدوات — اختار الإجابة الأقرب ليك. والنتيجة استرشادية وليست دقيقة 100%، فالأفضل تجرب أكتر من طريقة وتسأل أكتر من خبير قبل ما تاخد قرار نهائي.')
html=html.replace('السؤال 1 من 8','السؤال 1 من 10')
old='''<button class="btn btn-primary" onclick="openCareerRoadmap('cyber')">شوف الـRoadmap بتاعتي →</button>'''
new='''<button class="btn btn-primary" id="results-roadmap-btn">شوف الـRoadmap بتاعتي →</button>'''
html=html.replace(old,new)
# Add small disclaimer below strengths if absent
needle='''      <div style="text-align:center; margin-top:44px;">'''
insert='''      <p style="max-width:760px;margin:24px auto 0;text-align:center;color:var(--ink-soft);font-size:13px;line-height:1.9;">الاختبار ده استكشافي ومش دقيق بنسبة 100%. ممكن تجرب أكتر من طريقة لاكتشاف نفسك، وتقرأ عن المجالات، وتسأل أكتر من خبير شغال في المجال قبل ما تختار طريقك.</p>\n\n'''
html=html.replace(needle,insert+needle,1)
(p/'index.html').write_text(html)
