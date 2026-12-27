// Karton sahne motoru: ham WebGL2. Tek güneş, yumuşak gölge (yakında keskin, uzakta geniş), kâğıdın arkasından sızan ışık,
// tepeden açıklık (köşe koyuluğu), alan derinliği, ışıltı. Çizim listesi her karede baştan kurulur.
const Motor = (() => {
  let gl, W, H, P = {}, FB = {}, liste = [], dokular = {}, SM = 2048, TM = 512, MS = 4;
  const VS = `#version 300 es
  layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec3 aU; // aU.z = kenar
  uniform mat4 uM, uVP; uniform vec4 uBuk; // x: x'e göre bükülme, y: y'ye göre bükülme, z: burkulma
  out vec3 vP, vN, vU, vL;
  void main(){ vec3 p=aP, n=aN; 
    p.z += uBuk.x*p.x*p.x + uBuk.y*p.y*p.y + uBuk.z*p.x*p.y;
    n = normalize(n - vec3(2.*uBuk.x*aP.x+uBuk.z*aP.y, 2.*uBuk.y*aP.y+uBuk.z*aP.x, 0.)*n.z);
    vec4 w=uM*vec4(p,1.); vP=w.xyz; mat3 m3=mat3(uM); vN=mat3(cross(m3[1],m3[2]),cross(m3[2],m3[0]),cross(m3[0],m3[1]))*n; vU=aU; vL=aP; gl_Position=uVP*w; }`;
  const FSg = `#version 300 es
  precision highp float; in vec3 vP,vN,vU,vL; uniform vec2 uKirpY; uniform vec4 uKirp; uniform sampler2D uTex; uniform float uKesik; void main(){ if(vL.x<uKirp.x||vL.x>uKirp.y||vL.z<uKirp.z||vL.z>uKirp.w||vL.y<uKirpY.x||vL.y>uKirpY.y) discard; if(uKesik>.5 && texture(uTex,vU.xy).a<.5) discard; }`;
  const FS = `#version 300 es
  precision highp float; precision highp sampler2DShadow;
  in vec3 vP, vN, vU, vL; out vec4 o;
  uniform sampler2D uTex, uDoku, uHarf, uSmD, uTmD; uniform sampler2DShadow uSm;
  uniform mat4 uSV, uTV; uniform vec3 uGoz, uL, uGun, uGok, uYer, uSis, uSisG, uDol, uDolR; uniform vec4 uTint, uSisP; // sisP: yoğunluk, yükseklik, başlangıç, en çok
  uniform vec4 uMal; // x: arkadan sızma, y: harf, z: doku gücü, w: parlaklık(yaldız)
  uniform vec4 uHp; // harf: xy kayma, z ölçek, w eşik yönü
  uniform vec4 uOdak; // uzaklık, güç, en çok, yakın güç
  uniform float uTexVar, uIsir, uGolY, uSaydam, uPoz, uGolAl, uDokO, uKat, uKesik, uAyna, uAk; uniform vec3 uKenar, uMur; uniform vec2 uKirpY; uniform vec4 uKirp;
  const vec2 PD[16]=vec2[](vec2(-.942,-.399),vec2(.946,-.769),vec2(-.094,-.929),vec2(.345,.294),vec2(-.916,.458),vec2(-.815,-.879),vec2(-.383,.277),vec2(.975,.756),vec2(.443,-.975),vec2(.537,-.474),vec2(-.265,-.418),vec2(.792,.191),vec2(-.242,.997),vec2(-.814,.914),vec2(.199,.786),vec2(.143,-.141));
  float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
  float golge(vec3 p, float ndl){
    vec4 s=uSV*vec4(p,1.); vec3 c=s.xyz*.5+.5; if(c.x<0.||c.x>1.||c.y<0.||c.y>1.||c.z>1.) return 1.;
    float a=ign(gl_FragCoord.xy)*6.2832; mat2 R=mat2(cos(a),sin(a),-sin(a),cos(a));
    float eng=0., n=0.; float ara=uGolY*.035;
    for(int i=0;i<8;i++){ float d=texture(uSmD,c.xy+R*PD[i*2]*ara).r; if(d<c.z-.0006){eng+=d;n+=1.;} }
    if(n<.5) return 1.;
    float pen=clamp((c.z-eng/n)*uGolY, .0006, .013);
    float g=0.; for(int i=0;i<16;i++) g+=texture(uSm, vec3(c.xy+R*PD[i]*pen, c.z-.0004-pen*.06)); for(int i=0;i<8;i++) g+=texture(uSm, vec3(c.xy-R*PD[i]*pen*.62, c.z-.0004-pen*.06)); return smoothstep(.02,.98,g/24.); }
  float acik(vec3 p, vec3 n){ // tepeden açıklık
    vec4 s=uTV*vec4(p+n*.06,1.); vec3 c=s.xyz*.5+.5; if(c.x<0.||c.x>1.||c.y<0.||c.y>1.) return 1.;
    float a=ign(gl_FragCoord.xy+17.)*6.2832; mat2 R=mat2(cos(a),sin(a),-sin(a),cos(a)); float g=0.;
    for(int i=0;i<14;i++){ float d=texture(uTmD,c.xy+R*PD[i]*.030).r; g+= (d<c.z-.004)? 1.-smoothstep(0.,.25,c.z-d)*.55-.25 : 1.; } return g/14.; }
  void main(){
    if(vL.x<uKirp.x||vL.x>uKirp.y||vL.z<uKirp.z||vL.z>uKirp.w||vL.y<uKirpY.x||vL.y>uKirpY.y) discard;
    vec3 N=normalize(vN); vec3 Vd=uGoz-vP; float uz=length(Vd); Vd/=uz; if(dot(N,Vd)<0.) N=-N;
    vec4 t = uTexVar>.5 ? texture(uTex,vU.xy) : vec4(1.); if(uKesik>.5 && t.a<.5) discard; vec3 alb = pow(t.rgb,vec3(2.2))*uTint.rgb; if(uAk>0.){ float al=dot(alb,vec3(.3,.6,.1)); alb=mix(alb,vec3(.84,.81,.74)*(.84+.30*smoothstep(0.,.6,al)),smoothstep(.010,.075,al)*uAk); }
    alb = mix(alb, uKenar, vU.z);
    // kâğıt lifi: aynı doku hem renk hem eğim
    vec3 an=abs(N); vec2 dv = uDokO>0. ? (an.y>.7? vP.xz : (an.x>an.z? vP.zy : vP.xy))*uDokO : vL.xy*(-uDokO);
    vec4 d=texture(uDoku,dv); vec2 eg=(d.xy-.5)*uMal.z; vec3 T=normalize(cross(vec3(0.,1.,.001),N)+vec3(.0001)), B=cross(N,T);
    N=normalize(N+T*eg.x+B*eg.y); alb*= 1.+(d.z-.5)*.34*min(1.,uMal.z*2.);
    if(uKat>0.){ float kt=uKat*exp(-uz*.045); float m=min(vU.x,min(vU.y,1.-vU.x-vU.y)); float w=fwidth(m)*1.1+.006; alb=mix(alb,alb*1.22+.03,(1.-smoothstep(w*.4,w*1.4,m))*kt); alb*=1.-.22*kt*(smoothstep(w,w*2.2,m)-smoothstep(w*2.,w*7.,m)); }
    // harf
    if(uMal.y>0.001 && vU.z<.5){ vec2 hv=vec2(vL.x*uAyna,-vL.y)*uHp.z+uHp.xy; vec4 h=texture(uHarf,hv); float rs=h.g*.75+.25*fract(hv.x*.31+hv.y*.17+h.b); if(uHp.w!=0.) rs=clamp(.5+vL.y*uHp.w,0.,1.)*.72+.28*rs; float e=smoothstep(.0,.10,uMal.y*1.12-rs); alb=mix(alb,uMur,h.r*e*.88); }
    float ndl=dot(N,uL); float yon=ndl>=0.?1.:-1.;
    vec3 pg=vP+normalize(vN)*sign(dot(vN,uL))*.012+uL*(ndl<0.?.22:.012);
    float g = uGolAl>.5 ? golge(pg,abs(ndl)) : 1.;
    float on=max(ndl,0.), ar=max(-ndl,0.);
    float ac=acik(vP,N);
    vec3 r = alb*uGun*on*g;
    r += alb*pow(max(alb,vec3(.02)),vec3(.55))*uGun*ar*g*uMal.x*1.5;          // arkadan vuran ışık
    r += alb*mix(uYer,uGok,N.y*.5+.5)*ac;
    r += alb*uDolR*(.5+.5*dot(N,uDol))*mix(.5,1.,ac);
    vec3 Hh=normalize(uL+Vd); float sp=pow(max(dot(N,Hh),0.),mix(14.,70.,uMal.w)); r += uGun*sp*g*mix(.03,.9,uMal.w)*mix(vec3(1.),alb*2.2,uMal.w)*step(0.,ndl);
    if(uMal.w>.01){ vec3 Rr=reflect(-Vd,N); float cv=.5+.5*Rr.y; r+=alb*uMal.w*mix(uYer*1.2,uGok*1.8+uGun*.25,smoothstep(.25,.9,cv)); }
    r += alb*uIsir;
    // havadaki toz
    float sg=pow(max(dot(-Vd,uL),0.),5.); vec3 sr=mix(uSis,uSisG,sg);
    float sk=(1.-exp(-max(uz-uSisP.z,0.)*uSisP.x*exp(-max(vP.y,0.)*uSisP.y)))*uSisP.w; r=mix(r,sr,sk);
    r*=uPoz; r=(r*(2.51*r+.03))/(r*(2.43*r+.59)+.14); r=pow(clamp(r,0.,1.),vec3(1./2.2));
    float co=clamp(uz>uOdak.x ? (uz-uOdak.x)/uz*uOdak.y : (uOdak.x-uz)/uz*uOdak.w, 0., uOdak.z);
    o=vec4(r, uSaydam<1. ? uSaydam*t.a*uTint.a : co); if(uSaydam<1.) o.rgb*=o.a; }`;
  const VQ = `#version 300 es
  out vec2 u; void main(){ vec2 p=vec2((gl_VertexID<<1)&2, gl_VertexID&2); u=p; gl_Position=vec4(p*2.-1.,0.,1.);} `;
  const FGok = `#version 300 es
  precision highp float; in vec2 u; out vec4 o; uniform vec3 uUst,uAlt,uGunR; uniform vec4 uGunY; uniform float uPoz,uEn,uUfuk,uCo; uniform sampler2D uDoku;
  void main(){ float y=clamp((u.y-uUfuk)/(1.-uUfuk),0.,1.); vec3 r=mix(uAlt,uUst,pow(y,.62)); 
    vec2 d=(u-uGunY.xy)*vec2(uEn,1.); float l=length(d); r+=uGunR*(exp(-l*l*uGunY.z)*.55+exp(-l*uGunY.w)*.5);
    vec4 k=texture(uDoku,u*vec2(uEn,1.)*1.7); r*=1.+(k.z-.5)*.13+(k.x-.5)*.10;
    r*=uPoz; r=(r*(2.51*r+.03))/(r*(2.43*r+.59)+.14); o=vec4(pow(clamp(r,0.,1.),vec3(1./2.2)),uCo); }`;
  const FKuc = `#version 300 es
  precision highp float; in vec2 u; out vec4 o; uniform sampler2D uA; uniform vec2 uB;
  void main(){ vec4 a=texture(uA,u+uB*vec2(-.5,-.5)),b=texture(uA,u+uB*vec2(.5,-.5)),c=texture(uA,u+uB*vec2(-.5,.5)),d=texture(uA,u+uB*vec2(.5,.5)); o=(a+b+c+d)*.25; o.a=max(max(a.a,b.a),max(c.a,d.a))*.5+o.a*.5; }`;
  const FBul = `#version 300 es
  precision highp float; in vec2 u; out vec4 o; uniform sampler2D uA; uniform vec2 uB; uniform float uR; // yarım boy, altın sarmal
  void main(){ vec4 m=texture(uA,u); float co=m.a*uR; vec3 t=m.rgb; float w=1.; float a=0.;
    for(int i=1;i<=26;i++){ float r=sqrt(float(i)/26.); a+=2.39996; vec2 k=vec2(cos(a),sin(a))*r; float R=uR*1.; vec4 s=texture(uA,u+k*uB*R); float cr=s.a*uR; 
      float al = clamp((max(cr,min(co,cr+1.))-r*R)*.7+.5,0.,1.); vec3 c=s.rgb; float pr=1.+dot(c,vec3(.33))*dot(c,vec3(.33))*1.6; t+=c*al*pr; w+=al*pr; }
    o=vec4(t/w,m.a); }`;
  const FIsi = `#version 300 es
  precision highp float; in vec2 u; out vec4 o; uniform sampler2D uA; uniform vec2 uB; uniform float uE;
  void main(){ vec3 s=vec3(0.); float w=0.; for(int i=-8;i<=8;i++){ float k=exp(-float(i*i)/28.); vec3 c=texture(uA,u+uB*float(i)).rgb; if(uE>0.) c*=smoothstep(uE,1.,max(c.r,max(c.g,c.b))); s+=c*k; w+=k; } o=vec4(s/w,1.); }`;
  const FSon = `#version 300 es
  precision highp float; in vec2 u; out vec4 o; uniform sampler2D uA,uB,uI,uDoku; uniform vec4 uAy; uniform vec4 uRen; uniform float uEn, uKar; uniform vec2 uKay;
  // uAy: ışıltı, köşe karartma, tane, doygunluk   uRen: kontrast, ısı, karartma, -
  void main(){ vec4 s=texture(uA,u); vec4 b=texture(uB,u); vec3 c=mix(s.rgb,b.rgb,smoothstep(.06,.30,max(s.a,b.a)));
    vec3 i=texture(uI,u).rgb; c=1.-(1.-c)*(1.-i*uAy.x);
    float l=dot(c,vec3(.3,.59,.11)); c=mix(vec3(l),c,uAy.w); c=mix(c,smoothstep(0.,1.,c),uRen.x); c*=vec3(1.+uRen.y*.07,1.,1.-uRen.y*.08);
    vec2 q=(u-.5)*vec2(uEn*.62,1.); c*=1.-uAy.y*smoothstep(.22,.95,dot(q,q)*1.9);
    float n=texture(uDoku,u*vec2(uEn,1.)*2.3+uKay).w-.5; c+=n*uAy.z*(1.-abs(l*2.-1.)*.5);
    o=vec4(c*uRen.z,1.); }`;
  const prog = (v, f) => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(h)); gl.attachShader(p, h); }
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    const u = {}; const n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = { l: gl.getUniformLocation(p, a.name), t: a.type }; } return { p, u }; };
  const koy = (pr, ad, v) => { const x = pr.u[ad]; if (!x) return; switch (x.t) { case gl.FLOAT: gl.uniform1f(x.l, v); break; case gl.FLOAT_VEC2: gl.uniform2fv(x.l, v); break; case gl.FLOAT_VEC3: gl.uniform3fv(x.l, v); break; case gl.FLOAT_VEC4: gl.uniform4fv(x.l, v); break; case gl.FLOAT_MAT4: gl.uniformMatrix4fv(x.l, false, v); break; default: gl.uniform1i(x.l, v); } };
  const bag = (i, t) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t); };
  const hedef = (w, h, ic, fmt, tip, sz = gl.LINEAR) => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, ic, w, h, 0, fmt, tip, null); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, sz], [gl.TEXTURE_MAG_FILTER, sz], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); return t; };
  function derinlik(n) {
    const t = hedef(n, n, gl.DEPTH_COMPONENT24, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, gl.NEAREST); const f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, t, 0); gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); return { t, f, n };
  }
  function kur(tuval, sec = {}) {
    gl = tuval.getContext('webgl2', { antialias: false, alpha: false, preserveDrawingBuffer: true }); W = tuval.width; H = tuval.height; SM = sec.golge || 2048; gl.getExtension('EXT_color_buffer_float'); MS = sec.ms ?? 4;
    P.ana = prog(VS, FS); P.g = prog(VS, FSg); P.gok = prog(VQ, FGok); P.kuc = prog(VQ, FKuc); P.bul = prog(VQ, FBul); P.isi = prog(VQ, FIsi); P.son = prog(VQ, FSon);
    FB.sm = derinlik(SM); FB.tm = derinlik(TM);
    FB.kars = gl.createSampler(); gl.samplerParameteri(FB.kars, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.samplerParameteri(FB.kars, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL); gl.samplerParameteri(FB.kars, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.samplerParameteri(FB.kars, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.samplerParameteri(FB.kars, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.samplerParameteri(FB.kars, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    const f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f); const rb = (ic, at) => { const r = gl.createRenderbuffer(); gl.bindRenderbuffer(gl.RENDERBUFFER, r); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, MS, ic, W, H); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, at, gl.RENDERBUFFER, r); };
    rb(gl.RGBA8, gl.COLOR_ATTACHMENT0); rb(gl.DEPTH_COMPONENT24, gl.DEPTH_ATTACHMENT); FB.ms = f;
    const renkli = (w, h) => { const t = hedef(w, h, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE), q = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, q); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); return { t, f: q, w, h }; };
    FB.duz = renkli(W, H); FB.yar = renkli(W >> 1, H >> 1); FB.bul = renkli(W >> 1, H >> 1); FB.i1 = renkli(W >> 2, H >> 2); FB.i2 = renkli(W >> 2, H >> 2);
    FB.bos = gl.createVertexArray();
    return gl;
  }
  function doku(kaynak, { tekrar = false, mip = true } = {}) { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    if (kaynak.veri) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, kaynak.w, kaynak.h, 0, gl.RGBA, gl.UNSIGNED_BYTE, kaynak.veri); else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE, kaynak);
    if (mip) gl.generateMipmap(gl.TEXTURE_2D); const s = tekrar ? gl.REPEAT : gl.CLAMP_TO_EDGE; gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, s); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, s);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); const an = gl.getExtension('EXT_texture_filter_anisotropic'); if (an && mip) gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 4); return t; }
  function orgu(v, ix) { const a = gl.createVertexArray(); gl.bindVertexArray(a); const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW); [0, 1, 2].forEach(i => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 36, i * 12); }); const e = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, e); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(ix), gl.STATIC_DRAW); gl.bindVertexArray(null); return { a, n: ix.length }; }
  // o: {tex, tint, sizma, harf, doku, yaldiz, kenar, buk, saydam, golgesiz (gölge düşürmez), golgeAl, isir, dokuOlcek}
  let kok = null; const ciz = (o, m, s = {}) => { if (!o) throw new Error("boş parça"); liste.push({ o, m: kok ? M.carp(kok, m) : m, s, ak: window.AKG || 0 }); };
  const VARS = { tint: [1, 1, 1, 1], sizma: .45, harf: 0, doku: .30, yaldiz: 0, kenar: [.72, .60, .42], buk: [0, 0, 0, 0], saydam: 1, golgeAl: 1, isir: 0, kirp: [-1e6, 1e6, -1e6, 1e6], kirpY: [-1e6, 1e6], dokuOlcek: .55, kat: 0, harfYer: [0, 0, .42, 0], murekkep: [.035, .022, .016], ak: 0 };
  function bitir(k) { // k: kamera, ışık, sis, post ayarları
    const en = W / H, goz = k.goz, VPk = M.carp(M.mercek(k.fov * DER, en, k.yakin || .08, k.uzak || 400), M.carp(M.dz((k.egim || 0) * DER), M.bak(goz, k.hedef)));
    const L = V.birim(k.gunes), gm = k.golgeMerkez || k.hedef, gr = k.golgeYari || 12;
    const SV = M.carp(M.dik(-gr, gr, -gr, gr, 0, gr * 6), M.bak(V.top(gm, V.kat(L, gr * 3)), gm, Math.abs(L[1]) > .98 ? [0, 0, 1] : [0, 1, 0]));
    const TV = M.carp(M.dik(-gr, gr, -gr, gr, 0, gr * 2), M.bak([gm[0], k.tepeY || gr * 1.2, gm[2]], [gm[0], 0, gm[2]], [0, 0, 1]));
    gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.disable(gl.BLEND); gl.disable(gl.CULL_FACE);
    // gölge ve tepe geçişi
    gl.useProgram(P.g.p); for (const [f, vp] of [[FB.sm, SV], [FB.tm, TV]]) { gl.bindFramebuffer(gl.FRAMEBUFFER, f.f); gl.viewport(0, 0, f.n, f.n); gl.clear(gl.DEPTH_BUFFER_BIT); koy(P.g, 'uVP', vp); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(1.2, 2); for (const { o, m, s } of liste) { if (s.golgesiz || (s.saydam ?? 1) < 1) continue; const ke = o.kesik ? 1 : 0; koy(P.g, 'uKesik', ke); if (ke) { bag(0, o.tex); koy(P.g, 'uTex', 0); } koy(P.g, 'uM', m); koy(P.g, 'uBuk', s.buk || VARS.buk); koy(P.g, 'uKirp', s.kirp || VARS.kirp); koy(P.g, 'uKirpY', s.kirpY || VARS.kirpY); gl.bindVertexArray(o.a); gl.drawElements(gl.TRIANGLES, o.n, gl.UNSIGNED_INT, 0); } gl.disable(gl.POLYGON_OFFSET_FILL); }
    // ana geçiş
    gl.bindFramebuffer(gl.FRAMEBUFFER, FB.ms); gl.viewport(0, 0, W, H); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.depthMask(false); gl.disable(gl.DEPTH_TEST); gl.useProgram(P.gok.p); gl.bindVertexArray(FB.bos); bag(1, dokular.kagit); koy(P.gok, 'uDoku', 1);
    const g3 = M.nokta(VPk, V.top(goz, V.kat(L, 100))), arka = V.nokta(L, V.birim(V.cik(k.hedef, goz))) < 0; const uf = M.nokta(VPk, [goz[0] + (k.hedef[0] - goz[0]) * 1000, 0, goz[2] + (k.hedef[2] - goz[2]) * 1000]);
    koy(P.gok, 'uUst', k.gokUst); koy(P.gok, 'uAlt', k.gokAlt); koy(P.gok, 'uGunR', arka ? [0, 0, 0] : k.gunHale || [0, 0, 0]); koy(P.gok, 'uGunY', [g3[0] * .5 + .5, g3[1] * .5 + .5, k.haleDar || 60, k.haleGen || 3.2]); koy(P.gok, 'uPoz', k.poz || 1); koy(P.gok, 'uEn', en); koy(P.gok, 'uUfuk', kis(uf[1] * .5 + .5, -1, .95)); koy(P.gok, 'uCo', Math.min((k.odakGuc ?? 1.2), k.odakEn ?? 1) * (k.gokBulanik ?? 1));
    gl.drawArrays(gl.TRIANGLES, 0, 3); gl.enable(gl.DEPTH_TEST); gl.depthMask(true);
    const A = P.ana; gl.useProgram(A.p); bag(1, dokular.kagit); bag(2, dokular.harf); bag(3, FB.sm.t); bag(4, FB.sm.t); gl.bindSampler(4, FB.kars); bag(5, FB.tm.t);
    koy(A, 'uTex', 0); koy(A, 'uDoku', 1); koy(A, 'uHarf', 2); koy(A, 'uSmD', 3); koy(A, 'uSm', 4); koy(A, 'uTmD', 5); koy(A, 'uVP', VPk); koy(A, 'uSV', SV); koy(A, 'uTV', TV); koy(A, 'uGoz', goz); koy(A, 'uL', L); koy(A, 'uGun', k.gunR); koy(A, 'uGok', k.ortamUst); koy(A, 'uYer', k.ortamAlt); koy(A, 'uDol', V.birim(k.dolgu || [-.6, .3, .7])); koy(A, 'uDolR', k.dolguR || [0, 0, 0]); koy(A, 'uSis', k.sis || [.5, .5, .5]); koy(A, 'uSisG', k.sisGun || k.sis || [.5, .5, .5]); koy(A, 'uSisP', k.sisP || [0, .1, 0, 1]); koy(A, 'uPoz', k.poz || 1); koy(A, 'uGolY', k.golgeYumusak ?? .55); koy(A, 'uOdak', [k.odak || 8, k.odakGuc ?? 1.2, k.odakEn ?? 1, k.odakYakin ?? k.odakGuc ?? 1.2]);
    const say = [], op = []; for (const x of liste) if (!x.s.gizli) ((x.s.saydam ?? 1) < 1 ? say : op).push(x);
    const uzak = x => { const c = x.s.merkez || [x.m[12], x.m[13], x.m[14]]; return V.boy(V.cik(c, goz)); }; op.sort((a, b) => uzak(a) - uzak(b)); say.sort((a, b) => uzak(b) - uzak(a));
    const bas = ({ o, m, s, ak }) => { const q = (n) => s[n] ?? o[n] ?? VARS[n]; koy(A, 'uM', m); const tex = s.tex || o.tex; koy(A, 'uTexVar', tex ? 1 : 0); koy(A, 'uKesik', o.kesik ? 1 : 0); koy(A, 'uAyna', s.ayna ? -1 : 1); if (tex) bag(0, tex); const ti = q('tint'); koy(A, 'uTint', ti.length === 4 ? ti : [...ti, 1]); koy(A, 'uMal', [q('sizma'), q('harf'), q('doku'), q('yaldiz')]); koy(A, 'uKenar', q('kenar')); koy(A, 'uBuk', q('buk')); koy(A, 'uSaydam', q('saydam')); koy(A, 'uGolAl', q('golgeAl')); koy(A, 'uIsir', q('isir')); koy(A, 'uDokO', q('dokuOlcek')); koy(A, 'uKat', q('kat')); koy(A, 'uAk', Math.max(q('ak'), ak || 0)); koy(A, 'uKirp', q('kirp')); koy(A, 'uKirpY', q('kirpY')); koy(A, 'uHp', q('harfYer')); koy(A, 'uMur', q('murekkep')); gl.bindVertexArray(o.a); gl.drawElements(gl.TRIANGLES, o.n, gl.UNSIGNED_INT, 0); };
    op.forEach(bas); if (say.length) { gl.enable(gl.BLEND); gl.blendFuncSeparate(gl.ONE, gl.ONE_MINUS_SRC_ALPHA, gl.ZERO, gl.ONE); gl.depthMask(false); say.forEach(bas); gl.depthMask(true); gl.disable(gl.BLEND); }
    gl.bindSampler(4, null);
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, FB.ms); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, FB.duz.f); gl.blitFramebuffer(0, 0, W, H, 0, 0, W, H, gl.COLOR_BUFFER_BIT, gl.NEAREST);
    gl.disable(gl.DEPTH_TEST); gl.bindVertexArray(FB.bos); const tam = (p, h, u) => { gl.useProgram(p.p); gl.bindFramebuffer(gl.FRAMEBUFFER, h ? h.f : null); gl.viewport(0, 0, h ? h.w : W, h ? h.h : H); for (const a in u) koy(p, a, u[a]); gl.drawArrays(gl.TRIANGLES, 0, 3); };
    bag(0, FB.duz.t); tam(P.kuc, FB.yar, { uA: 0, uB: [1 / W, 1 / H] });
    bag(0, FB.yar.t); tam(P.bul, FB.bul, { uA: 0, uB: [2 / W, 2 / H], uR: (k.odakPx ?? 13) * H / 1080 });
    bag(0, FB.yar.t); tam(P.isi, FB.i1, { uA: 0, uB: [4 / W * 1.4, 0], uE: k.isilEsik ?? .72 }); bag(0, FB.i1.t); tam(P.isi, FB.i2, { uA: 0, uB: [0, 4 / H * 1.4], uE: 0 }); bag(0, FB.i2.t); tam(P.isi, FB.i1, { uA: 0, uB: [4 / W * 3, 0], uE: 0 }); bag(0, FB.i1.t); tam(P.isi, FB.i2, { uA: 0, uB: [0, 4 / H * 3], uE: 0 });
    bag(0, FB.duz.t); bag(2, FB.bul.t); bag(3, FB.i2.t); bag(1, dokular.kagit); tam(P.son, null, { uA: 0, uB: 2, uI: 3, uDoku: 1, uEn: en, uAy: [k.isilti ?? .35, k.kose ?? .42, k.tane ?? .05, k.doygun ?? 1.05], uRen: [k.kontrast ?? .35, k.isi ?? 0, k.karart ?? 1, 0], uKay: k.taneKay || [0, 0] });
    const n = liste.length; liste = []; return { n, VPk };
  }
  return { set kok(m) { kok = m; }, kur, doku, orgu, ciz, bitir, dokular, get gl() { return gl; }, get boy() { return [W, H]; } };
})();
