<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101b35">
<title>MEHAR VELLUM — AI Intelligence Studio</title>
<style>
:root{--bg:#0b1222;--panel:#121e35;--panel2:#172642;--line:#2b3c5d;--gold:#d6b36a;--mint:#55c6a4;--text:#edf2fb;--muted:#a9b6ca;--danger:#ff8f8f}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at 15% 0%,#1a2b4c 0,#0b1222 42%);color:var(--text);font:15px/1.55 system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif}
header{padding:22px max(16px,calc((100% - 1180px)/2));border-bottom:1px solid #263653;background:#0c1528e8;position:sticky;top:0;z-index:5;backdrop-filter:blur(12px)}
.brand{display:flex;align-items:center;gap:12px}.logo{width:44px;height:44px;border-radius:14px;background:linear-gradient(135deg,var(--gold),#876d3e);display:grid;place-items:center;color:#101827;font-weight:900;font-size:20px}.brand h1{font-size:19px;letter-spacing:.08em;margin:0}.brand p{margin:2px 0 0;color:var(--muted);font-size:12px}
.wrap{max-width:1180px;margin:auto;padding:22px 16px 60px}.notice{border:1px solid #715d35;background:#2c2619;color:#f5dfae;padding:12px 14px;border-radius:12px;margin-bottom:18px;font-size:13px}
.layout{display:grid;grid-template-columns:245px minmax(0,1fr);gap:18px}.sidebar,.panel{background:linear-gradient(180deg,#14213a,#101a2e);border:1px solid var(--line);border-radius:17px}
.sidebar{padding:12px;height:max-content;position:sticky;top:100px}.navbtn{width:100%;text-align:left;border:0;background:transparent;color:var(--muted);padding:12px;border-radius:10px;font-size:14px;cursor:pointer;margin:2px 0}.navbtn.active,.navbtn:hover{background:#233655;color:#fff}.navbtn span{display:inline-block;width:26px}
main{min-width:0}.panel{padding:20px;margin-bottom:16px}.panel h2{margin:0 0 5px;font-size:21px}.sub{color:var(--muted);margin:0 0 18px;font-size:13px}
.row{display:grid;grid-template-columns:1fr 1fr;gap:13px}.field{margin:0 0 13px}label{display:block;font-size:13px;color:#d5deed;margin-bottom:6px}input,select,textarea{width:100%;background:#0b1528;border:1px solid #344867;border-radius:10px;padding:11px 12px;color:var(--text);font:inherit;outline:none}input:focus,select:focus,textarea:focus{border-color:var(--gold)}textarea{min-height:105px;resize:vertical}.small{font-size:12px;color:var(--muted)}
button,.btn{border:1px solid #5d5034;background:linear-gradient(135deg,#e1c17b,#b18d4d);color:#172033;font-weight:750;padding:11px 16px;border-radius:10px;cursor:pointer;font-size:14px}.btn-secondary{background:#1b2b47;border-color:#3c5277;color:#eaf0fa}.btn-danger{background:#3a2028;border-color:#70404a;color:#ffd7d7}.actions{display:flex;flex-wrap:wrap;gap:9px;margin-top:12px}.upload{border:1px dashed #647999;border-radius:13px;padding:16px;text-align:center;background:#0d182b}.upload input{border:0;background:transparent;padding:8px}.preview{max-width:100%;max-height:260px;border-radius:12px;margin-top:10px;display:none}
.output{white-space:pre-wrap;background:#091426;border:1px solid #293d5c;border-radius:12px;padding:16px;min-height:160px;color:#e8eef8;overflow-wrap:anywhere}.status{font-size:13px;color:var(--mint);min-height:22px;margin-top:9px}.hidden{display:none!important}.tag{display:inline-block;border:1px solid #3b5275;border-radius:30px;padding:4px 9px;color:#bdcbe0;font-size:11px;margin:3px 4px 3px 0}
footer{text-align:center;color:#8291a8;font-size:12px;margin-top:25px}
@media(max-width:760px){header{position:static}.layout{grid-template-columns:1fr}.sidebar{position:static;display:grid;grid-template-columns:1fr 1fr;gap:3px}.navbtn{padding:10px 8px;font-size:12px}.row{grid-template-columns:1fr}.panel{padding:16px}.wrap{padding-top:14px}}
</style>
</head>
<body>
<header><div class="brand"><div class="logo">MV</div><div><h1>MEHAR VELLUM</h1><p>AI INTELLIGENCE & CREATIVE STUDIO</p></div></div></header>
<div class="wrap">
<div class="notice"><b>API key safety:</b> Add your own Gemini API key to use AI. This starter is a static GitHub Pages app, so the key is used in your browser and is not suitable for a public app with a shared secret key. Never paste a key you do not own. For public customers, connect a secure backend before launch.</div>
<div class="layout">
<nav class="sidebar">
<button class="navbtn active" data-tab="product"><span>🛍️</span> Product Intelligence</button>
<button class="navbtn" data-tab="creative"><span>✍️</span> Creative Writing</button>
<button class="navbtn" data-tab="chat"><span>💬</span> AI Assistant</button>
<button class="navbtn" data-tab="voice"><span>🔊</span> Read Aloud</button>
<button class="navbtn" data-tab="settings"><span>⚙️</span> API Settings</button>
</nav>
<main>
<section id="product" class="tab">
<div class="panel">
<h2>Product Intelligence & AI Marketing Studio</h2><p class="sub">Upload a product photo and create a complete marketing package. The AI must separate visible facts from unknown details.</p>
<div class="field"><label>Product image</label><div class="upload">📷 Choose a product photo<input id="productImage" type="file" accept="image/png,image/jpeg,image/webp"><img id="preview" class="preview" alt="Product preview"></div><div class="small">JPG, PNG or WEBP. Use a clear photo with readable labels if possible.</div></div>
<div class="row">
<div class="field"><label>Product name (optional)</label><input id="productName" placeholder="Enter name if known"></div>
<div class="field"><label>Output language</label><select id="language"><option>Roman Urdu</option><option>Urdu</option><option>Sindhi</option><option>Hindi</option><option>English</option><option>Arabic</option><option>Punjabi</option></select></div>
</div>
<div class="field"><label>Verified details only (optional)</label><textarea id="verified" placeholder="Add confirmed price, brand, material, size, weight, warranty, specifications, stock or offer. Leave unknown fields blank."></textarea></div>
<div class="row">
<div class="field"><label>Market / platform</label><select id="platform"><option>All platforms</option><option>Facebook</option><option>Instagram</option><option>TikTok</option><option>Daraz</option><option>Website / online store</option></select></div>
<div class="field"><label>Ad video duration</label><select id="duration"><option>15 seconds</option><option>30 seconds</option><option>60 seconds</option></select></div>
</div>
<div class="actions"><button id="analyzeBtn">✨ Generate Complete Marketing Package</button><button class="btn-secondary" id="clearProduct">Clear</button></div>
<div id="productStatus" class="status" role="status"></div>
</div>
<div class="panel"><h2>Generated Marketing Package</h2><p class="sub">Review all claims before publishing. Copy or download the result.</p><div id="productOutput" class="output">Your product analysis and marketing content will appear here.</div><div class="actions"><button class="btn-secondary" data-copy="productOutput">Copy result</button><button class="btn-secondary" data-download="productOutput" data-filename="mehar-product-marketing.txt">Download TXT</button></div></div>
</section>

<section id="creative" class="tab hidden">
<div class="panel"><h2>Creative Writing Studio</h2><p class="sub">Create stories, scripts, dialogues, poems and voice-ready narration.</p>
<div class="row"><div class="field"><label>Content type</label><select id="creativeType"><option>Short story</option><option>Video script</option><option>Wedding song lyrics</option><option>Qawwali lyrics</option><option>Product advertisement</option><option>Islamic / educational story</option><option>Social media post</option><option>Poem</option></select></div><div class="field"><label>Language</label><select id="creativeLanguage"><option>Roman Urdu</option><option>Urdu</option><option>Sindhi</option><option>Hindi</option><option>English</option><option>Arabic</option><option>Punjabi</option></select></div></div>
<div class="field"><label>Topic, characters, names and instructions</label><textarea id="creativePrompt" placeholder="Describe what you want. For a wedding song, provide the bride/groom names, relationship and mood."></textarea></div>
<div class="actions"><button id="creativeBtn">Generate Content</button></div><div id="creativeStatus" class="status"></div></div>
<div class="panel"><h2>Creative Result</h2><div id="creativeOutput" class="output">Your creative content will appear here.</div><div class="actions"><button class="btn-secondary" data-copy="creativeOutput">Copy</button><button class="btn-secondary" data-download="creativeOutput" data-filename="mehar-creative-content.txt">Download TXT</button></div></div>
</section>

<section id="chat" class="tab hidden">
<div class="panel"><h2>MEHAR AI Assistant</h2><p class="sub">Ask questions, brainstorm ideas or request help with your content.</p>
<div class="field"><label>Your message</label><textarea id="chatPrompt" placeholder="Assalam-o-Alaikum! How can you help me?"></textarea></div>
<div class="actions"><button id="chatBtn">Send Message</button><button class="btn-secondary" id="clearChat">Clear chat</button></div><div id="chatStatus" class="status"></div></div>
<div class="panel"><h2>Conversation</h2><div id="chatOutput" class="output">Your conversation will appear here.</div><div class="actions"><button class="btn-secondary" data-copy="chatOutput">Copy conversation</button></div></div>
</section>

<section id="voice" class="tab hidden">
<div class="panel"><h2>Read Aloud Studio</h2><p class="sub">Use the voices available on your Android device/browser. Voice availability and pronunciation vary by device and language.</p>
<div class="field"><label>Text to speak</label><textarea id="voiceText" placeholder="Paste your story, script or lyrics here..."></textarea></div>
<div class="row"><div class="field"><label>Voice language</label><select id="voiceLanguage"><option value="ur-PK">Urdu (Pakistan)</option><option value="sd">Sindhi</option><option value="hi-IN">Hindi</option><option value="en-US">English</option><option value="ar-SA">Arabic</option><option value="pa-IN">Punjabi</option></select></div><div class="field"><label>Speech speed</label><select id="voiceRate"><option value="0.85">Slow</option><option value="1" selected>Normal</option><option value="1.15">Fast</option></select></div></div>
<div class="actions"><button id="speakBtn">▶ Play voice</button><button class="btn-secondary" id="pauseBtn">Pause / Resume</button><button class="btn-danger" id="stopBtn">Stop</button></div><div id="voiceStatus" class="status"></div></div>
</section>

<section id="settings" class="tab hidden">
<div class="panel"><h2>Gemini API Settings</h2><p class="sub">Create your key in Google AI Studio and paste it below. Do not put your key into the source code or a public GitHub repository.</p>
<div class="field"><label>Gemini API key</label><input id="apiKey" type="password" autocomplete="off" placeholder="Paste your Gemini API key"></div>
<div class="field"><label>Model</label><select id="model"><option value="gemini-2.5-flash">gemini-2.5-flash</option><option value="gemini-2.0-flash">gemini-2.0-flash</option></select></div>
<div class="actions"><button id="saveSettings">Use key for this session</button><button class="btn-secondary" id="forgetKey">Forget key</button></div><div id="settingsStatus" class="status"></div>
<p class="small">The key stays in this page's memory only and is cleared when the page is refreshed. Do not use this direct-browser setup for a public customer-facing service. A secure server-side proxy is required for that.</p>
</div>
<div class="panel"><h2>How to get a key</h2><ol class="small"><li>Open <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Google AI Studio API keys</a>.</li><li>Create an API key under your Google account.</li><li>Paste it into the API Settings tab above.</li><li>Check Google's current quotas, pricing and terms before commercial use.</li></ol></div>
</section>
</main></div>
<footer>MEHAR VELLUM · AI-powered creative and product content workspace</footer>
</div>
<script>
(() => {
"use strict";
let apiKey = "";
let model = "gemini-2.5-flash";
let imageData = null;
let imageMime = null;
const $ = id => document.getElementById(id);
const setStatus = (id, msg, bad=false) => { $(id).textContent=msg; $(id).style.color=bad?"#ff9b9b":"#55c6a4"; };
document.querySelectorAll(".navbtn").forEach(btn=>btn.addEventListener("click",()=>{
 document.querySelectorAll(".navbtn").forEach(b=>b.classList.toggle("active",b===btn));
 document.querySelectorAll(".tab").forEach(t=>t.classList.toggle("hidden",t.id!==btn.dataset.tab));
}));
$("apiKey").addEventListener("input",()=>{apiKey=$("apiKey").value.trim();});
$("model").addEventListener("change",()=>model=$("model").value);
$("saveSettings").addEventListener("click",()=>{apiKey=$("apiKey").value.trim();model=$("model").value;if(!apiKey){setStatus("settingsStatus","Please paste your API key.",true);return;}setStatus("settingsStatus","API key is active for this page session. It is not saved.");});
$("forgetKey").addEventListener("click",()=>{apiKey="";$("apiKey").value="";setStatus("settingsStatus","API key cleared from this page.");});
async function gemini(prompt, image=null) {
 if(!apiKey) throw new Error("Please add your Gemini API key in API Settings first.");
 const parts=[{text:prompt}];
 if(image) parts.push({inline_data:{mime_type:image.mime,data:image.data}});
 const url=`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(apiKey)}`;
 const response=await fetch(url,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({contents:[{role:"user",parts}],generationConfig:{temperature:0.65,topP:0.9,maxOutputTokens:8192}})});
 const data=await response.json();
 if(!response.ok) throw new Error(data?.error?.message || `Gemini request failed (${response.status}). Check API key, model access and quota.`);
 const text=data?.candidates?.[0]?.content?.parts?.map(p=>p.text||"").join("\n").trim();
 if(!text) throw new Error("The AI returned no text. Please try again.");
 return text;
}
$("productImage").addEventListener("change", async e=>{
 const file=e.target.files?.[0]; imageData=null; imageMime=null;
 if(!file){$("preview").style.display="none";return;}
 if(!["image/jpeg","image/png","image/webp"].includes(file.type)){setStatus("productStatus","Please choose JPG, PNG or WEBP.",true);e.target.value="";return;}
 if(file.size>8*1024*1024){setStatus("productStatus","Image is too large. Please use an image under 8 MB.",true);e.target.value="";return;}
 const dataUrl=await new Promise((resolve,reject)=>{const r=new FileReader();r.onload=()=>resolve(r.result);r.onerror=reject;r.readAsDataURL(file);});
 imageData=String(dataUrl).split(",")[1];imageMime=file.type;
 $("preview").src=dataUrl;$("preview").style.display="block";setStatus("productStatus","Image ready for analysis.");
});
$("analyzeBtn").addEventListener("click",async()=>{
 if(!imageData){setStatus("productStatus","Please upload a product image first.",true);return;}
 const lang=$("language").value, name=$("productName").value.trim()||"Not provided";
 const verified=$("verified").value.trim()||"No verified product details supplied";
 const platform=$("platform").value,duration=$("duration").value;
 const prompt=`You are MEHAR VELLUM Product Intelligence & AI Marketing Studio. Analyze the attached product image and create a complete marketing package in ${lang}.
Product name supplied by user: ${name}
User-provided VERIFIED details: ${verified}
Preferred platform: ${platform}. Ad duration: ${duration}.
STRICT ACCURACY RULES:
- Separate directly visible observations from uncertain inferences.
- Never invent or assume brand, price, discount, warranty, material, weight, dimensions, stock, certification, technical specifications, origin, safety claims or performance.
- If text on packaging is not clearly readable, say "Not clear in image".
- Do not claim a feature unless visibly supported or supplied in verified details.
- Mark unknown information as "Not provided / needs confirmation".
- Do not silently fill gaps with generic factual claims. You may write persuasive copy based only on confirmed facts and carefully worded visible observations.
- If product identity itself is uncertain, explain the uncertainty and ask for a clearer image/name.
OUTPUT with clear headings:
1. IMAGE ANALYSIS: what is visible; likely product category (label as likely if uncertain); visible label text; confidence/limitations.
2. PRODUCT DESCRIPTION: short, detailed, professional sales, website/store description.
3. PRODUCT HIGHLIGHTS: visible/verified features, benefits (avoid unsupported promises), possible uses clearly marked if inferred, specifications table with unknowns flagged, unique points.
4. MARKETING CONTENT: 5 titles, 5 headlines, 5 selling points, customer benefits, possible target audience, problems it may help with (avoid medical/safety claims), CTA.
5. SOCIAL MEDIA ADS: Facebook primary text/headline; Instagram caption and ${duration} Reels script with scene-by-scene visuals and voiceover; TikTok hook/script/caption; hashtags.
6. E-COMMERCE: Daraz title, description, bullet points, SEO keywords, meta description.
7. MISSING DETAILS TO CONFIRM: ask only for important missing facts such as price, brand, material, dimensions, weight, warranty and model. Do not assume any of them.
8. PUBLISHING CHECKLIST: list every claim that owner should verify before publishing.
Write naturally and professionally in ${lang}.`;
 try{$("analyzeBtn").disabled=true;$("analyzeBtn").textContent="Analyzing image…";setStatus("productStatus","Analyzing image and preparing content…");const result=await gemini(prompt,{mime:imageMime,data:imageData});$("productOutput").textContent=result;setStatus("productStatus","Marketing package generated. Review all details before publishing.");}
 catch(err){setStatus("productStatus",err.message,true);}
 finally{$("analyzeBtn").disabled=false;$("analyzeBtn").textContent="✨ Generate Complete Marketing Package";}
});
$("clearProduct").addEventListener("click",()=>{$("productImage").value="";$("preview").style.display="none";imageData=null;imageMime=null;$("productName").value="";$("verified").value="";$("productOutput").textContent="Your product analysis and marketing content will appear here.";setStatus("productStatus","Cleared.");});
$("creativeBtn").addEventListener("click",async()=>{
 const topic=$("creativePrompt").value.trim();if(!topic){setStatus("creativeStatus","Please describe your idea first.",true);return;}
 const type=$("creativeType").value,lang=$("creativeLanguage").value;
 try{$("creativeBtn").disabled=true;setStatus("creativeStatus","Creating…");const result=await gemini(`You are a skilled multilingual creative writer. Create ${type} in ${lang}. User brief: ${topic}. Follow the brief closely. Do not invent real product facts, personal endorsements or factual claims. For songs, provide original lyrics, section labels (intro/verse/chorus/bridge/outro) and a suggested musical arrangement separately. Do not imitate a living artist or copy existing copyrighted lyrics.`);$("creativeOutput").textContent=result;setStatus("creativeStatus","Content generated.");}
 catch(err){setStatus("creativeStatus",err.message,true);}finally{$("creativeBtn").disabled=false;}
});
let history=[];
$("chatBtn").addEventListener("click",async()=>{
 const msg=$("chatPrompt").value.trim();if(!msg){setStatus("chatStatus","Write a message first.",true);return;}
 try{$("chatBtn").disabled=true;setStatus("chatStatus","Thinking…");const prior=history.slice(-8).map(x=>`${x.role}: ${x.text}`).join("\n");const answer=await gemini(`You are MEHAR VELLUM, a respectful and helpful creative/business assistant. Reply clearly. Do not invent product facts or claim actions you have not performed. Conversation so far:\n${prior}\nuser: ${msg}`);history.push({role:"user",text:msg},{role:"assistant",text:answer});$("chatOutput").textContent=history.map(x=>(x.role==="user"?"YOU":"MEHAR VELLUM")+":\n"+x.text).join("\n\n");$("chatPrompt").value="";setStatus("chatStatus","Reply received.");}
 catch(err){setStatus("chatStatus",err.message,true);}finally{$("chatBtn").disabled=false;}
});
$("clearChat").addEventListener("click",()=>{history=[];$("chatOutput").textContent="Your conversation will appear here.";});
$("speakBtn").addEventListener("click",()=>{
 const text=$("voiceText").value.trim();if(!text){setStatus("voiceStatus","Please enter text to speak.",true);return;}
 if(!("speechSynthesis" in window)){setStatus("voiceStatus","Speech is not supported in this browser.",true);return;}
 speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(text);u.lang=$("voiceLanguage").value;u.rate=Number($("voiceRate").value);u.onstart=()=>setStatus("voiceStatus","Speaking…");u.onend=()=>setStatus("voiceStatus","Finished.");u.onerror=()=>setStatus("voiceStatus","Voice playback failed. Try another language/voice.",true);speechSynthesis.speak(u);
});
$("pauseBtn").addEventListener("click",()=>{if(!("speechSynthesis" in window))return;if(speechSynthesis.paused)speechSynthesis.resume();else speechSynthesis.pause();});
$("stopBtn").addEventListener("click",()=>{if("speechSynthesis" in window)speechSynthesis.cancel();setStatus("voiceStatus","Stopped.");});
document.querySelectorAll("[data-copy]").forEach(b=>b.addEventListener("click",async()=>{const text=$(b.dataset.copy).textContent;try{await navigator.clipboard.writeText(text);b.textContent="Copied!";setTimeout(()=>b.textContent="Copy",1200);}catch{setStatus("productStatus","Copy not available. Select the text and copy manually.",true);}}));
document.querySelectorAll("[data-download]").forEach(b=>b.addEventListener("click",()=>{const text=$(b.dataset.download).textContent;const blob=new Blob([text],{type:"text/plain;charset=utf-8"});const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=b.dataset.filename;a.click();URL.revokeObjectURL(a.href);}));
})();
</script>
</body>
</html>
