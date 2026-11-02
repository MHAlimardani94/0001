const pptxgen = require('pptxgenjs');
const p = new pptxgen(); p.layout='LAYOUT_WIDE'; // 13.33 x 7.5
const F='Tahoma', INK='2B2B2B', PINK='FF6FA3', MINT='5CC8A8', SUN='FFD166', SKY='7FB8F0', PAPER='FFFFFF', GRID='E8EEF5';
const R={rtlMode:true, align:'right', fontFace:F, color:INK, isTextBox:true};
function paper(s){ s.background={color:PAPER};
  for(let y=0.5;y<7.5;y+=0.5) s.addShape(p.ShapeType.line,{x:0,y,w:13.33,h:0,line:{color:GRID,width:0.75}});
}
function doodles(s){ // little hand-drawn stars & squiggle
  s.addText('✦',{x:0.4,y:0.3,w:0.6,h:0.6,fontSize:26,color:PINK,isTextBox:true});
  s.addText('✧',{x:0.9,y:6.6,w:0.5,h:0.5,fontSize:20,color:SKY,isTextBox:true});
  s.addText('〰',{x:11.9,y:6.7,w:1,h:0.5,fontSize:22,color:MINT,isTextBox:true});
}
function title(s,t,n){ paper(s); doodles(s);
  s.addText(t,{...R,x:1.2,y:0.35,w:11.5,h:0.9,fontSize:32,bold:true});
  s.addShape(p.ShapeType.ellipse,{x:12.45,y:6.85,w:0.55,h:0.45,fill:{color:SUN},line:{color:INK,width:1.5}});
  s.addText(String(n),{x:12.45,y:6.85,w:0.55,h:0.45,align:'center',fontSize:12,fontFace:F,color:INK,isTextBox:true});
}
function card(s,x,y,w,h,fill,head,body,hs=18,bs=14){
  s.addShape(p.ShapeType.roundRect,{x:x+0.07,y:y+0.07,w,h,rectRadius:0.18,fill:{color:INK},line:{color:INK,width:0}});
  s.addShape(p.ShapeType.roundRect,{x,y,w,h,rectRadius:0.18,fill:{color:fill},line:{color:INK,width:2}});
  const runs=[{text:head,options:{bold:true,fontSize:hs,breakLine:true}}];
  if(body) runs.push({text:body,options:{fontSize:bs}});
  s.addText(runs,{...R,x:x+0.2,y:y+0.1,w:w-0.4,h:h-0.2,valign:'top',paraSpaceAfter:6});
}
function arrow(s,x,y,w){ s.addShape(p.ShapeType.line,{x,y,w,h:0,line:{color:INK,width:2.5,dashType:'dash',beginArrowType:'triangle'}}); }
const ax={catAxisLabelFontFace:F,valAxisLabelFontFace:F,catAxisLabelColor:INK,valAxisLabelColor:INK,catAxisLabelFontSize:12,valAxisLabelFontSize:11,valGridLine:{color:'DDDDDD',size:0.75},catGridLine:{style:'none'},titleFontFace:F,titleFontSize:14,titleColor:INK,dataLabelFontFace:F,dataLabelFontSize:11,dataLabelColor:INK,plotArea:{fill:{color:'FFFFFF'}}};
let n=0, s;

// 1 title
s=p.addSlide(); paper(s); n++;
s.addShape(p.ShapeType.ellipse,{x:9.6,y:4.3,w:2.6,h:2.6,fill:{color:SUN},line:{color:INK,width:2,dashType:'dash'}});
s.addText('♪',{x:9.6,y:4.3,w:2.6,h:2.6,align:'center',fontSize:90,color:INK,isTextBox:true});
s.addShape(p.ShapeType.ellipse,{x:1,y:4.8,w:1.4,h:1.4,fill:{color:PINK},line:{color:INK,width:2}});
s.addText('👁',{x:1,y:4.8,w:1.4,h:1.4,align:'center',fontSize:40,isTextBox:true});
s.addText('بازسازی شناختی نقد صنعت فرهنگ آدرنو',{...R,x:1,y:1.2,w:11.3,h:1.2,fontSize:40,bold:true});
s.addText('آزمون استانداردسازی در موزیک‌ویدئوهای کی‌پاپ: از محصول تا نگاه بیننده',{...R,x:1,y:2.4,w:11.3,h:0.8,fontSize:22,color:'555555'});
s.addText('گزارش پیشرفت رساله‌ی دکتری جامعه‌شناسی | مهر ۱۴۰۵',{...R,x:3,y:3.4,w:9.3,h:0.6,fontSize:16,color:PINK,bold:true});
doodles(s);

// 2 question
s=p.addSlide(); title(s,'پرسش: آیا استانداردسازی را می‌شود اندازه گرفت؟',++n);
card(s,7.0,1.6,5.6,2.3,SKY,'آدرنو گفت…','محصول فرهنگی صنعتی از قالب ثابت ساخته می‌شود و تفاوت‌ها فقط در سطح‌اند (شبه‌فردیت‌سازی).');
card(s,0.8,1.6,5.6,2.3,MINT,'ما می‌پرسیم…','اگر قالب واقعی است، باید در خود ویدئوها دیده شود و الگوی نگاه بیننده را هم شکل دهد.');
card(s,3.9,4.4,5.6,2.0,SUN,'دو گام','۱) سنجش قالب در محصول  ۲) پیامد آن در نگاه بیننده');
arrow(s,6.5,2.75,0.45);

// 3 design flow
s=p.addSlide(); title(s,'طرح پژوهش در دو مطالعه',++n);
const steps=[['۱۰۵ ویدئو','پیکره‌ی کی‌پاپ',PINK],['شاخص متوازن','شباهت کسینوسی، نیمی زن و نیمی مرد',SKY],['اعتبارسنجی','کدگذاری انسانی و اشباع',MINT],['۸ محرک','۴ بالا، ۴ پایین + ۴ ایندی',SUN],['ردیابی نگاه','وبکم، حدود ۱۰ دقیقه',PINK]];
steps.forEach((st,i)=>{ const x=10.6-i*2.45; card(s,x,2.4,2.1,2.4,st[2],st[0],st[1],18,13); if(i<4) arrow(s,x-0.33,3.6,0.3);});
s.addText('مطالعه‌ی محصول (کامل شد)',{...R,x:5.6,y:5.3,w:7,h:0.5,fontSize:16,bold:true,color:MINT});
s.addText('مطالعه‌ی نگاه (در حال گردآوری)',{...R,x:0.8,y:5.3,w:4.5,h:0.5,fontSize:16,bold:true,color:PINK});

// 4 corpus
s=p.addSlide(); title(s,'پیکره: ۱۰۵ موزیک‌ویدئو، نمونه‌گیری هدفمند',++n);
s.addChart(p.ChartType.doughnut,[{name:'سال',labels:['۲۰۲۲ تا ۲۰۲۴','سایر سال‌ها'],values:[81,24]}],
 {x:0.8,y:1.5,w:5,h:5,holeSize:55,chartColors:[PINK,GRID],showPercent:false,showValue:true,dataLabelColor:INK,dataLabelFontSize:14,showLegend:true,legendPos:'b',legendFontFace:F,legendFontSize:12,showTitle:true,title:'تعداد ویدئو بر حسب دوره',titleFontFace:F,titleFontSize:14});
card(s,6.5,1.6,6,4.6,'FFFFFF','معیارهای راهنما',
 '• گروه‌ها و خواننده‌های شناخته‌شده\n• حدود ۳۰ میلیون بازدید یوتیوب یا بیشتر\n• سال‌های اخیر (بازه‌ی کل ۲۰۱۸ تا ۲۰۲۶)\n\nفهرست کاملی از همه‌ی ویدئوهای کی‌پاپ وجود ندارد، پس نمونه‌گیری تصادفی ممکن نبود.\nپیکره پیش از ساخت شاخص قفل شد.',18,15);

// 5 saturation
s=p.addSlide(); title(s,'اشباع پیکره: رتبه‌بندی از حدود ۵۰ ویدئو پایدار است',++n);
s.addChart(p.ChartType.line,[
 {name:'میانه',labels:['30','50','70','90'],values:[.969,.985,.992,.997]},
 {name:'صدک ۲٫۵',labels:['30','50','70','90'],values:[.897,.947,.975,.990]},
 {name:'آستانه .۹۰',labels:['30','50','70','90'],values:[.90,.90,.90,.90]}],
 {...ax,x:0.6,y:1.4,w:7.6,h:5.3,chartColors:[SKY,PINK,'999999'],lineSize:3,lineDataSymbolSize:9,valAxisMinVal:0.85,valAxisMaxVal:1,valAxisLabelFormatCode:'0.00',showLegend:true,legendPos:'b',legendFontFace:F,showTitle:true,title:'rho رتبه‌بندی با پیکره‌ی کامل (۵۰۰ نمونه در هر اندازه)',showCatAxisTitle:true,catAxisTitle:'تعداد ویدئوی زیرنمونه',catAxisTitleFontFace:F});
card(s,8.6,1.6,4.1,2.4,SUN,'قاعده‌ی از پیش تعیین‌شده','اشباع از کوچک‌ترین اندازه‌ای که صدک ۲٫۵ آن دست‌کم .۹۰ باشد.',17,14);
card(s,8.6,4.3,4.1,2.2,MINT,'چرا ۱۰۵؟','افزودن ویدئو با همین معیارها رتبه‌بندی را عوض نمی‌کند.',17,14);

// 6 reliability
s=p.addSlide(); title(s,'کدگذاری انسانی: پایایی میان دو کدگذار',++n);
const cats=['رقص گروهی','روایت','سهم رقص هماهنگ','جنسیت اجراکننده','سهم صحنه‌ی ساختگی','سهم خطاب به دوربین','تیپیک بودن','رقص‌بریک','قاب‌بندی جنسی‌شده','حرکت شاخص','نمای نزدیک تکی'];
const al=[1,1,1,1,.94,.81,.79,.69,.40,.39,-.22];
s.addChart(p.ChartType.bar,[{name:'آلفا',labels:cats,values:al}],
 {...ax,x:0.6,y:1.3,w:8.4,h:5.8,barDir:'bar',chartColors:al.map(v=>v>=.67?'5CC8A8':'FF6FA3'),showValue:true,dataLabelPosition:'outEnd',dataLabelFormatCode:'0.00',valAxisMinVal:-0.4,valAxisMaxVal:1.1,showLegend:false,showTitle:true,title:'آلفای کریپندورف روی ۶ ویدئوی مشترک',catAxisOrientation:'maxMin'});
card(s,9.4,1.6,3.3,2.3,'FFFFFF','آستانه: .۶۷','سبز: پایا\nصورتی: زیر آستانه، فقط اکتشافی',17,14);
card(s,9.4,4.2,3.3,2.4,SUN,'۳۰ ویدئو','دو کدگذار مستقل؛ ۶ ویدئو مشترک. جلسه‌ی آموزشی برگزار نشد (انحراف گزارش‌شده).',17,13);

// 7 V1
s=p.addSlide(); title(s,'روایی همگرا: شواهد اولیه و محدود',++n);
const stats=[['.36','انطباق با قالب\nبازه .۰۰ تا .۶۵، p = .051',PINK],['.28','فقط مقوله‌های پایا',SKY],['.26','تعداد عناصر قالب',MINT],['.19','داوری تیپیک بودن',SUN]];
stats.forEach((t,i)=>{const x=9.7-i*3.0; s.addShape(p.ShapeType.ellipse,{x,y:1.6,w:2.6,h:2.6,fill:{color:t[2]},line:{color:INK,width:2.5}});
 s.addText(t[0],{x,y:1.6,w:2.6,h:2.6,align:'center',fontSize:48,bold:true,fontFace:F,color:INK,isTextBox:true});
 s.addText(t[1],{...R,align:'center',x:x-0.2,y:4.35,w:3.0,h:1.0,fontSize:13});});
card(s,0.8,5.5,11.7,1.3,'FFFFFF','شاخص بخشی از قالبی را که انسان می‌بیند می‌سنجد، ولی با آن یکی نیست.','آستانه‌ی ثبت‌شده rho ≥ .30 به‌سختی برآورده شد؛ نمونه از دو سر و میانه‌ی توزیع آمده و همبستگی را بزرگ‌تر نشان می‌دهد.',17,13);

// 8 tertiles chart
s=p.addSlide(); title(s,'دو سر پیکره: اسکلت اجرا در سر بالا ثابت است',++n);
const lab=['رقص گروهی','حرکت شاخص','رقص‌بریک','روایت','قاب‌بندی جنسی‌شده'];
s.addChart(p.ChartType.bar,[
 {name:'پایین',labels:lab,values:[.70,.65,.70,1.00,.55]},
 {name:'میانه',labels:lab,values:[1.00,.85,.75,.80,.30]},
 {name:'بالا',labels:lab,values:[1.00,1.00,1.00,.70,.10]}],
 {...ax,x:0.6,y:1.3,w:8.2,h:5.6,barDir:'col',barGrouping:'clustered',chartColors:[SKY,SUN,PINK],showValue:true,dataLabelPosition:'outEnd',dataLabelFormatCode:'0.00',dataLabelFontSize:9,valAxisMinVal:0,valAxisMaxVal:1.15,showLegend:true,legendPos:'b',legendFontFace:F,showTitle:true,title:'میانگین هر مقوله در سه‌کِ شاخص'});
card(s,9.2,1.5,3.5,2.5,PINK,'سر بالا','اسکلت کامل؛ تمایز در رنگ و حال‌وهوا. «بدون تمایز» (یادداشت کدگذار).',17,13);
card(s,9.2,4.3,3.5,2.3,SKY,'سر پایین','تفاوت در خود اسکلت: «بی‌رقص»، «روایی‌تر».',17,13);

// 9 pseudo-indiv + body
s=p.addSlide(); title(s,'دو خوانش از یافته‌ها',++n);
card(s,6.9,1.6,5.7,4.6,MINT,'الگوی سازگار با شبه‌فردیت‌سازی','اسکلت اجرا (رقص گروهی، حرکت شاخص، رقص‌بریک) در ویدئوهای استانداردتر ثابت است و تفاوت به سطح می‌رود.\n\nخوانش توصیفی است، نه اثبات سازوکار صنعتی.',20,15);
card(s,0.8,1.6,5.7,4.6,SUN,'بدن به‌جای قالب؟','قاب‌بندی جنسی‌شده با شاخص رابطه‌ی منفی دارد: rho = −.37، p = .047؛ بیشتر در ویدئوهای زنان.\n\nفقط فرضیه: آلفای این مقوله .۴۰ است.',20,15);

// 10 stimuli table
s=p.addSlide(); title(s,'هشت محرک مطالعه‌ی نگاه',++n);
const H=(t)=>({text:t,options:{bold:true,fill:{color:SUN},align:'center'}});
const rows=[[H('خوانش'),H('سطح پایین'),H('سطح بالا'),H('')],
 ['تقابل تمیزتر: قاب‌بندی جنسی در هر دو سطح کم','V، FRI(END)S\nBTS، Take Two\n(بی‌رقص هماهنگ، تیپیک بودن ۱)','۲ قطعه با اسکلت کامل',{text:'مرد',options:{bold:true}}],
 ['همپوشانی کامل سطح و قاب‌بندی بدن','BABYMONSTER، I LIKE IT\nKISS OF LIFE، Sticky\n(مکان واقعی، قاب‌بندی جنسی ۲)','۲ قطعه با اسکلت کامل',{text:'زن',options:{bold:true}}]];
s.addTable(rows,{x:0.8,y:1.6,w:11.7,colW:[4.2,3.6,2.7,1.2],fontFace:F,fontSize:14,color:INK,border:{type:'solid',pt:2,color:INK},fill:{color:'FFFFFF'},valign:'middle',align:'center',rowH:[0.6,1.6,1.6]});
card(s,0.8,5.6,11.7,1.1,'FFFFFF','+ ۴ قطعه‌ی ایندی کره‌ای به‌عنوان مرجع؛ ۱۲ قطعه × ۲۰ ثانیه','',16,12);

// 11 gaze study
s=p.addSlide(); title(s,'مطالعه‌ی نگاه: نیمه‌پهنای بازه‌ی اطمینان با N',++n);
s.addChart(p.ChartType.line,[{name:'نیمه‌پهنا',labels:['15','25','30','45','100'],values:[.52,.40,.37,.30,.20]}],
 {...ax,x:0.6,y:1.3,w:7.4,h:5.5,chartColors:[PINK],lineSize:3,lineDataSymbolSize:10,showValue:true,dataLabelPosition:'t',dataLabelFormatCode:'0.00',valAxisMinVal:0,valAxisMaxVal:0.6,showLegend:false,showTitle:true,title:'تقریب 2/√N بر حسب dz',showCatAxisTitle:true,catAxisTitle:'تعداد شرکت‌کننده‌ی معتبر',catAxisTitleFontFace:F});
card(s,8.4,1.5,4.3,2.6,SKY,'قاعده‌ی توقف (ثبت‌شده)','۳۰ شرکت‌کننده‌ی معتبر، یا ۴۵ جذب‌شده، یا ۳ ماه. حداقل کفایت: ۲۵.',17,14);
card(s,8.4,4.4,4.3,2.2,MINT,'مطالعه‌ی اثبات مفهوم','هدف برآورد است، نه تأیید قطعی. از ۳۰ به ۴۵ دقت کمی بیشتر می‌شود.',17,14);

// 12 H's
s=p.addSlide(); title(s,'فرضیه‌ها و تحلیل‌های آماده',++n);
[['H1a','نگاه در قطعه‌های استانداردتر یکدست‌تر است (فقط درباره‌ی همین ۸ قطعه؛ رابطه، نه علت)',PINK],
 ['H1b / H1c','بازه‌های یک‌ثانیه‌ای و سطح قطعه (سلول 7b)؛ اگر مدل کامل برازش نشود، نامعین',SKY],
 ['حساسیت','بدون هندسه‌ی پیش‌فرض، حداقل ۸ نمونه، حذف نیم‌ثانیه پس از برش، بدون اصلاح رانش، فقط تثبیت‌ها',SUN],
 ['اشباع شرکت‌کننده','زیرنمونه‌های k = ۱۰، ۱۵، …؛ پایدار وقتی صدک ۱۰ rho ≥ .۹۰',MINT]]
 .forEach((r,i)=>card(s,0.8,1.4+i*1.35,11.7,1.15,r[2],r[0],r[1],17,13));

// 13 status
s=p.addSlide(); title(s,'وضعیت و گام‌های بعدی',++n);
const tl=[['✔','مطالعه‌ی محصول','کامل',MINT],['✔','پیش‌ثبت OSF','۲۱ مهر ۱۴۰۵',MINT],['⏳','گردآوری نگاه','در جریان؛ نسخه‌ی سایت 1.8.3',SUN],['○','تحلیل نگاه و فصل ۵','پس از قاعده‌ی توقف','FFFFFF']];
s.addShape(p.ShapeType.line,{x:1.5,y:3.6,w:10.3,h:0,line:{color:INK,width:3,dashType:'dash'}});
tl.forEach((t,i)=>{const x=10.6-i*3.0; s.addShape(p.ShapeType.ellipse,{x:x+0.4,y:3.0,w:1.2,h:1.2,fill:{color:t[3]},line:{color:INK,width:2.5}});
 s.addText(t[0],{x:x+0.4,y:3.0,w:1.2,h:1.2,align:'center',fontSize:28,isTextBox:true,fontFace:F,color:INK});
 s.addText([{text:t[1],options:{bold:true,fontSize:17,breakLine:true}},{text:t[2],options:{fontSize:13}}],{...R,align:'center',x:x-0.3,y:4.4,w:2.6,h:1.2});});
s.addText('هیچ نتیجه‌ای از داده‌ی نگاه هنوز وجود ندارد.',{...R,x:0.8,y:1.6,w:11.7,h:0.6,fontSize:18,color:PINK,bold:true,align:'center'});

// 14 thanks
s=p.addSlide(); paper(s); doodles(s);
s.addShape(p.ShapeType.ellipse,{x:4.9,y:1.6,w:3.5,h:3.5,fill:{color:PINK},line:{color:INK,width:3,dashType:'dash'}});
s.addText('؟',{x:4.9,y:1.6,w:3.5,h:3.5,align:'center',fontSize:120,bold:true,color:'FFFFFF',fontFace:F,isTextBox:true});
s.addText('سپاس؛ پرسش‌ها و پیشنهادها',{...R,align:'center',x:1,y:5.4,w:11.3,h:0.9,fontSize:32,bold:true});
p.writeFile({fileName:'/home/user/0001/deliverables/Presentation_Progress_Doodle_v1.pptx'}).then(()=>console.log('ok'));
