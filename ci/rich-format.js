/* Mail composer. Changes stay inside the editable message, away from recipients,
   signatures and quoted mail. Use native editing for IME, undo and multi-line ranges. */
window.MailRichFormat=(()=>{
  'use strict';
  const fonts=['Arial','Calibri','Courier New','Georgia','Helvetica','Tahoma','Times New Roman','Trebuchet MS','Verdana'];
  const sizes=[10,12,14,16,18,20,22,24,28,32,36,40,48];
  const colors=['#172b4d','#000000','#606c80','#ffffff','#b91c1c','#c2410c','#a16207','#15803d','#0e7490','#1d4ed8','#6d28d9','#be185d','#fecdd3','#ffed99','#bbf7d0','#bfdbfe'];
  const names=['Marineblauw','Zwart','Grijs','Wit','Rood','Oranje','Oker','Groen','Petrol','Blauw','Paars','Roze','Lichtroze','Geel','Lichtgroen','Lichtblauw'];
  const draw=d=>'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.85"><path d="'+d+'"/></svg>';
  const commands=[
    ['bold','Vet'],['italic','Cursief'],['underline','Onderstrepen','M6 3v7a6 6 0 0 0 12 0V3M4 21h16'],
    ['strikeThrough','Doorhalen','M17 7c0-5-11-5-11 0 0 2 2 3 4 4m4 2c2 1 4 2 4 4 0 5-12 5-12 0M3 12h18'],
    ['justifyLeft','Links uitlijnen','M3 5h18M3 10h11M3 15h18M3 20h9'],
    ['justifyCenter','Centreren','M3 5h18M7 10h10M3 15h18M8 20h8'],
    ['justifyRight','Rechts uitlijnen','M3 5h18M10 10h11M3 15h18M12 20h9'],
    ['insertUnorderedList','Opsomming','M9 5h12M9 12h12M9 19h12M3 5h1M3 12h1M3 19h1'],
    ['insertOrderedList','Genummerde lijst','M10 6h11M10 12h11M10 18h11M3 4l2-1v6M3 15c0-3 5-2 3 1l-3 4h4'],
    ['createLink','Link invoegen'],['removeFormat','Tekstopmaak wissen','M3 5h14m-7 0L6 19m8-6 7 7m0-7-7 7']
  ];
  const toggles=new Set(commands.slice(0,9).map(([name])=>name));
  const options=(values,unit='')=>values.map(v=>'<option value="'+v+'">'+v+unit+'</option>').join('');
  function toolbar(icon){
    const button=([name,label,path])=>'<button type="button" class="btn-icon" data-rich-command="'+name+'" title="'+label+'" aria-label="'+label+'"'+(toggles.has(name)?' aria-pressed="false"':'')+'>'+(path?draw(path):icon(name==='createLink'?'link':name))+'</button>';
    const picker=(id,label,value,path)=>'<button type="button" class="rich-color" title="'+label+'" aria-label="'+label+'" aria-controls="compose-palette" aria-expanded="false" data-palette="'+id+'">'+draw(path)+'<span aria-hidden="true" style="background-color:'+value+'"></span></button>';
    const palette='<div id="compose-palette" role="group" hidden><strong></strong>'+
      colors.map((color,i)=>'<button type="button" data-swatch="'+color+'" style="--swatch:'+color+'" title="'+names[i]+'" aria-label="'+names[i]+'"></button>').join('')+
      '<label>Andere kleur <input type="color" id="compose-color" value="#172b4d" aria-label="Andere tekstkleur"><input type="color" id="compose-highlight" value="#ffed99" aria-label="Andere markeerkleur"></label></div>';
    return '<div class="rich-format" role="group" aria-label="Tekstopmaak">'+
      '<div class="rich-main"><select id="compose-font" aria-label="Lettertype" title="Lettertype"><option value="" disabled selected>Lettertype</option>'+options(fonts)+'</select>'+
      '<select id="compose-size" aria-label="Lettergrootte in pixels" title="Lettergrootte in pixels"><option value="" disabled selected>Grootte</option>'+options(sizes,' px')+'</select>'+
      picker('color','Tekstkleur','#172b4d','M5 20 12 3l7 17M8 14h8')+
      picker('highlight','Markeerkleur','#ffed99','M16 3 5 14l5 5L21 8ZM6 15l-4 5h6l1-2')+
      '<datalist id="compose-colors">'+options(colors)+'</datalist>'+
      '<button class="btn-icon" type="button" data-more-format aria-controls="compose-formats" aria-expanded="false" aria-label="Meer opmaak" title="Meer opmaak">'+icon('more')+'</button></div>'+
      '<div id="compose-formats">'+[[0,4],[4,7],[7,9],[9,11]].map(([i,j])=>'<div class="rich-set">'+commands.slice(i,j).map(button).join('')+'</div>').join('')+'</div>'+
      '<button type="button" class="rich-preview" aria-pressed="false">Werkelijke opmaak</button>'+palette+'</div>';
  }

  // Native fontSize understands only seven legacy steps. Use a distinct step
  // as a temporary marker, then persist an explicit pixel size for mail clients.
  function applySize(root,px){
    const selection=window.getSelection();
    if(!sizes.includes(px)||!selection?.rangeCount)return;
    const range=selection.getRangeAt(0);
    for(const node of root.querySelectorAll('span[style],font[size]')){
      if(!range.intersectsNode(node))continue;
      if(['xxx-large','-webkit-xxx-large','xx-large'].includes(node.style.fontSize)||/^[67]$/.test(node.getAttribute('size')||'')){
        node.style.fontSize=px+'px';
        node.removeAttribute('size');
      }
    }
  }
  function hex(value){
    const rgb=value?.match(/^rgb\((\d+),\s*(\d+),\s*(\d+)\)$/);
    if(rgb)return '#'+rgb.slice(1).map(n=>Number(n).toString(16).padStart(2,'0')).join('');
    return /^#[a-f0-9]{6}$/i.test(value)?value:null;
  }
  let previous;
  function attach(editor,icon,notice){
    previous?.abort();
    if(!editor?.parentElement)return;
    const controller=previous=new AbortController();
    const on=(target,type,fn)=>target.addEventListener(type,fn,{signal:controller.signal});
    editor.insertAdjacentHTML('beforebegin',toolbar(icon));
    const bar=editor.previousElementSibling,dialog=editor.closest('dialog');
    const get=id=>bar.querySelector('#compose-'+id);
    const font=get('font'),size=get('size'),color=get('color'),highlight=get('highlight');
    const more=bar.querySelector('[data-more-format]'),preview=bar.querySelector('.rich-preview');
    const palette=get('palette'),pickers=[...bar.querySelectorAll('[data-palette]')];
    let picker=null;
    function openPalette(trigger){
      picker=trigger;
      palette.hidden=!trigger;
      for(const b of pickers)b.setAttribute('aria-expanded',String(b===trigger));
      if(!trigger)return;
      const label=trigger.getAttribute('aria-label');
      palette.setAttribute('aria-label',label);
      palette.querySelector('strong').textContent=label;
      color.hidden=trigger.dataset.palette!=='color';
      palette.querySelector('label').htmlFor=color.hidden?highlight.id:color.id;
      highlight.hidden=!color.hidden;
    }
    for(const trigger of pickers)on(trigger,'click',()=>openPalette(picker===trigger?null:trigger));
    on(palette,'click',event=>{
      const value=event.target.closest('[data-swatch]')?.dataset.swatch;
      if(!picker||!colors.includes(value))return;
      const control=get(picker.dataset.palette);
      swatch(control,value);
      control.dispatchEvent(new Event('change'));
    });
    on(dialog,'keydown',event=>{
      if(event.key==='Escape'&&picker){
        event.preventDefault();event.stopPropagation();
        const trigger=picker;openPalette(null);trigger.focus();
      }
    });
    on(dialog,'pointerdown',event=>{
      if(picker&&!palette.contains(event.target)&&!event.target.closest('[data-palette]'))openPalette(null);
    });
    const root=document.documentElement;
    const showPaper=on=>{
      editor.classList.toggle('rich-paper',on);
      preview.setAttribute('aria-pressed',String(on));
      preview.textContent=on?'Leesweergave':'Werkelijke opmaak';
      preview.title=on?'Toon je eigen leesinstellingen':'Bekijk de gekozen tekstkleuren en groottes';
    };
    showPaper(root.dataset.highContrast!=='true');
    on(dialog,'close',()=>{if(!dialog.open)controller.abort();});
    on(preview,'click',()=>showPaper(!editor.classList.contains('rich-paper')));
    on(more,'click',()=>more.setAttribute('aria-expanded',String(bar.classList.toggle('expanded'))));
    const selected=()=>{
      const sel=window.getSelection();
      if(!sel?.rangeCount)return null;
      const r=sel.getRangeAt(0);
      return editor.contains(r.commonAncestorContainer)?r:null;
    };
    let saved=null,pending={},editing=false;
    const sameCaret=(a,b)=>a&&b&&a.collapsed&&b.collapsed&&a.startContainer===b.startContainer&&a.startOffset===b.startOffset;
    function remember(){
      const r=selected();
      if(!r)return;
      if(!editing&&!sameCaret(r,saved))pending={};
      saved=r.cloneRange();
    }
    function restore(){
      if(!editor.isContentEditable||!dialog.open||editor.closest('[inert]'))return false;
      const target=saved?.cloneRange();
      editor.focus({preventScroll:true});
      const sel=window.getSelection();
      if(target&&editor.contains(target.commonAncestorContainer)){
        const current=selected();
        if(!sameCaret(current,target)){
          sel.removeAllRanges();sel.addRange(target);
        }
      }else if(!selected()){
        const end=document.createRange();end.selectNodeContents(editor);end.collapse(false);
        sel.removeAllRanges();sel.addRange(end);
      }
      return !!selected();
    }
    function swatch(control,value){
      if(value)control.value=value;
      bar.querySelector('[data-palette="'+(control===color?'color':'highlight')+'"] span').style.backgroundColor=control.value;
    }
    function display(){
      if(!selected())return;
      const start=selected().startContainer;
      const element=start.nodeType===1?start:start.parentElement;
      const style=getComputedStyle(element);
      const family=(pending.fontName||style.fontFamily).split(',')[0].replace(/["']/g,'').trim();
      font.value=fonts.find(f=>f.toLowerCase()===family.toLowerCase())||'';
      const px=pending.fontSize||parseFloat(style.fontSize);
      size.value=sizes.includes(px)?String(px):'';
      swatch(color,pending.foreColor||hex(style.color));
      swatch(highlight,pending.hiliteColor||hex(style.backgroundColor));
      for(const b of bar.querySelectorAll('[data-rich-command][aria-pressed]')){
        const name=b.dataset.richCommand;
        b.setAttribute('aria-pressed',String(pending[name]??document.queryCommandState(name)));
      }
    }
    function run(name,value){
      if(name==='fontSize'){
        const current=parseFloat(getComputedStyle(selected().startContainer.parentElement||editor).fontSize);
        // Avoid a no-op if the selected run already has the marker's size.
        return document.execCommand(name,false,current===48?'6':'7');
      }
      return document.execCommand(name,false,value??null);
    }
    function cssCommands(fn){
      const mode=document.queryCommandState('styleWithCSS');
      try{document.execCommand('styleWithCSS',false,true);fn();}
      finally{document.execCommand('styleWithCSS',false,mode);}
    }
    function format(name,value){
      if(!restore())return;
      if(name==='createLink'){
        value=prompt('Vul de volledige link in (https://… of mailto:…).','https://')?.trim();
        if(!value)return;
        if(!/^(https?:\/\/|mailto:)/i.test(value)){notice('Gebruik een https://-, http://- of mailto:-link.',true);return;}
        if(!restore())return;
      }
      const caret=selected().collapsed, before=editor.innerHTML;
      editing=true;
      try{
        cssCommands(()=>{
          if(name==='removeFormat')pending={};
          if(caret&&['bold','italic','underline','strikeThrough'].includes(name)){
            value=!(pending[name]??document.queryCommandState(name));
            if(document.queryCommandState(name)!==value)run(name);
            pending[name]=value;
          }else if(caret&&['fontName','fontSize','foreColor','hiliteColor'].includes(name)){
            pending[name]=value;run(name,value);
          }else if(name==='createLink'&&caret){
            const a=document.createElement('a');a.textContent=value;a.href=value;
            document.execCommand('insertHTML',false,a.outerHTML);
          }else{
            run(name,value);
            if(name==='fontSize')applySize(editor,value);
          }
        });
        remember();display();
        if(before!==editor.innerHTML)editor.dispatchEvent(new Event('input',{bubbles:true}));
      }finally{editing=false;}
    }
    // A native select or color chooser can take focus on touch devices.
    // Keep an editor-local range and reapply caret styles before the first input.
    on(document,'selectionchange',()=>{
      if(editing||document.activeElement!==editor)return;
      remember();display();
    });
    on(editor,'blur',remember);
    on(bar,'pointerdown',remember);
    on(bar,'mousedown',e=>{if(e.target.closest('button'))e.preventDefault();});
    on(bar,'click',e=>{
      const command=e.target.closest('[data-rich-command]')?.dataset.richCommand;
      if(commands.some(([name])=>name===command))format(command);
    });
    on(font,'change',()=>{if(fonts.includes(font.value))format('fontName',font.value);});
    on(size,'change',()=>{if(sizes.includes(+size.value))format('fontSize',+size.value);});
    for(const [control,name] of [[color,'foreColor'],[highlight,'hiliteColor']]){
      on(control,'input',()=>swatch(control));
      on(control,'change',()=>{const value=control.value;openPalette(null);if(hex(value))format(name,value);});
    }
    on(editor,'beforeinput',e=>{
      if(editing||!e.inputType?.startsWith('insert')||!sameCaret(saved,selected())||!Object.keys(pending).length)return;
      cssCommands(()=>{
        for(const [name,value] of Object.entries(pending))
          if(typeof value!=='boolean'||document.queryCommandState(name)!==value)run(name,value);
      });
    });
    on(editor,'input',e=>{
      if(editing||e.isComposing)return;
      if(e.inputType?.startsWith('insert'))applySize(editor,pending.fontSize);
      pending={};remember();display();
    });
    on(editor,'compositionend',()=>{applySize(editor,pending.fontSize);pending={};remember();});
  }
  return {attach,toolbar,fonts,sizes};
})();
