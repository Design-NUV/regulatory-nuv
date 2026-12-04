/* NUVIOR — hero "pathway" flow field.
   Raw WebGL particle ribbons that sweep in from the edges and converge on the
   pathway card, then one stream exits toward the top-right ("to clinic shelves").
   Decorative only: aria-hidden canvas, pauses off-screen, static frame for reduced motion. */
(function () {
  'use strict';
  var cv = document.querySelector('[data-flow]');
  if (!cv) return;
  var gl = cv.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power' });
  if (!gl) return;

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var small = window.matchMedia('(max-width: 980px)').matches;
  var hero = cv.closest('.hero-shell');
  var target = hero && hero.querySelector('.pcard');

  var VS = [
    'attribute vec4 a;',            // x phase, y angle seed, z radius seed, w seed
    'attribute float r;',           // ribbon index (0..3), 4 = dust
    'uniform float uT, uDpr, uH, uMS;',
    'uniform vec2 uM;',
    'uniform mat4 uP, uV;',
    'uniform vec3 uC[16];',
    'varying float vA; varying float vS; varying float vK;',
    'vec3 bez(vec3 p0, vec3 p1, vec3 p2, vec3 p3, float t){float s=1.-t;return s*s*s*p0+3.*s*s*t*p1+3.*s*t*t*p2+t*t*t*p3;}',
    'vec3 dbez(vec3 p0, vec3 p1, vec3 p2, vec3 p3, float t){float s=1.-t;return 3.*s*s*(p1-p0)+6.*s*t*(p2-p1)+3.*t*t*(p3-p2);}',
    'void main(){',
    '  vec3 pos; float alpha; float size;',
    '  if (r > 3.5) {',
    '    float t = uT * (0.015 + a.w * 0.02);',
    '    pos = vec3(a.y * 8.0 + sin(t + a.w * 9.0) * 0.4, a.z * 4.8 + fract(a.x + t * 0.25) * 1.2 - 0.6, -3.0 + a.w * 4.0);',
    '    alpha = 0.22 + 0.3 * a.w; size = 1.8 + a.w * 2.0; vS = 0.2; vK = 0.0;',
    '  } else {',
    '    int i = int(r + 0.5) * 4;',
    '    vec3 p0 = uC[i], p1 = uC[i+1], p2 = uC[i+2], p3 = uC[i+3];',
    '    float sp = 0.028 + a.w * 0.03;',
    '    float t = fract(a.x + uT * sp);',
    '    vec3 c = bez(p0, p1, p2, p3, t);',
    '    vec3 T = normalize(dbez(p0, p1, p2, p3, t));',
    '    vec3 N = normalize(cross(T, vec3(0.0, 0.0, 1.0)));',
    '    vec3 B = cross(T, N);',
    '    float w = r > 2.5 ? mix(0.05, 0.6, t) : mix(0.7, 0.04, pow(t, 0.85));',
    '    w *= 0.75 + 0.25 * sin(t * 9.0 + r * 2.1 + uT * 0.4);',
    '    float ang = a.y * 6.2832 + t * 4.0 + uT * 0.25 * (r > 1.5 ? -1.0 : 1.0);',
    '    float rad = w * sqrt(a.z);',
    '    pos = c + (N * cos(ang) + B * sin(ang) * 0.55) * rad;',
    '    float ends = smoothstep(0.0, 0.14, t) * (1.0 - smoothstep(r > 2.5 ? 0.7 : 0.86, 1.0, t));',
    '    float packet = step(0.988, a.w);',
    '    alpha = ends * (0.42 + 0.58 * a.w) + packet * ends * 0.8;',
    '    size = (2.3 + a.w * 2.8) * (1.0 + packet * 1.6);',
    '    vS = a.w; vK = packet;',
    '  }',
    // cursor field: particles part around the pointer; faster movement = stronger wake
    '  vec2 dm = pos.xy - uM; float f = uMS * exp(-dot(dm, dm) / 0.9);',
    '  pos.xy += normalize(dm + vec2(0.0001)) * f * 1.1; pos.z += f * 0.8;',
    '  alpha += f * 0.55; vK = max(vK, f * 0.9); size *= 1.0 + f * 0.6;',
    '  vec4 mv = uV * vec4(pos, 1.0);',
    '  gl_Position = uP * mv;',
    '  gl_PointSize = size * uDpr * (10.0 / -mv.z) * uH;',
    '  vA = alpha;',
    '}'
  ].join('\n');

  var FS = [
    'precision mediump float;',
    'varying float vA; varying float vS; varying float vK;',
    'void main(){',
    '  vec2 c = gl_PointCoord - 0.5; float d = length(c);',
    '  float m = smoothstep(0.5, 0.0, d); m *= m;',
    '  vec3 deep = vec3(0.16, 0.54, 0.56); vec3 teal = vec3(0.56, 0.77, 0.77); vec3 hot = vec3(0.86, 0.98, 0.96);',
    '  vec3 col = mix(mix(deep, teal, vS), hot, vK);',
    '  float a = m * vA;',
    '  gl_FragColor = vec4(col * a, a);',
    '}'
  ].join('\n');

  function sh(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; }
  var pr = gl.createProgram();
  try { gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); } catch (e) { return; }
  gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
  gl.useProgram(pr);

  // particles
  var PER = small ? 1100 : 2600, DUST = small ? 160 : 380, RIB = 4;
  var n = PER * RIB + DUST;
  var A = new Float32Array(n * 4), R = new Float32Array(n);
  function rnd(seed) { var x = Math.sin(seed * 127.1) * 43758.5453; return x - Math.floor(x); }
  for (var k = 0; k < n; k++) {
    var rib = k < PER * RIB ? k % RIB : 4;  // interleaved so a partial draw keeps every stream
    R[k] = rib;
    A[k * 4] = rnd(k + 0.11);
    A[k * 4 + 1] = rib === 4 ? rnd(k + 0.37) * 2 - 1 : rnd(k + 0.37);
    A[k * 4 + 2] = rib === 4 ? rnd(k + 0.71) * 2 - 1 : rnd(k + 0.71);
    A[k * 4 + 3] = Math.pow(rnd(k + 0.93), 1.6);
  }
  function buf(data, loc, size) { var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, size, gl.FLOAT, false, 0, 0); }
  buf(A, gl.getAttribLocation(pr, 'a'), 4);
  buf(R, gl.getAttribLocation(pr, 'r'), 1);

  var U = {}; ['uT', 'uDpr', 'uH', 'uP', 'uV', 'uC', 'uM', 'uMS'].forEach(function (u) { U[u] = gl.getUniformLocation(pr, u === 'uC' ? 'uC[0]' : u); });
  gl.disable(gl.DEPTH_TEST);
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.ONE, gl.ONE);

  // camera
  var FOV = 40 * Math.PI / 180, D = 10, aspect = 1, halfH = D * Math.tan(FOV / 2);
  function persp(f, asp, near, far) { var t = 1 / Math.tan(f / 2), nf = 1 / (near - far); return new Float32Array([t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (far + near) * nf, -1, 0, 0, 2 * far * near * nf, 0]); }
  function view(rx, ry, ty) {
    var cx = Math.cos(rx), sx = Math.sin(rx), cy = Math.cos(ry), sy = Math.sin(ry);
    // V = T(0,ty,-D) * Rx * Ry   (column-major)
    return new Float32Array([
      cy, sx * sy, -cx * sy, 0,
      0, cx, sx, 0,
      sy, -sx * cy, cx * cy, 0,
      0, ty, -D, 1
    ]);
  }

  // ribbons are anchored to the card so they converge on it at any viewport
  var C = new Float32Array(48);
  function setCurves() {
    var cr = hero.getBoundingClientRect();
    var E = [2.6, 0.2, 0];
    if (target) {
      var r = target.getBoundingClientRect();
      var nx = ((r.left + r.width * 0.42 - cr.left) / cr.width) * 2 - 1;
      var ny = 1 - ((r.top + r.height * 0.45 - cr.top) / cr.height) * 2;
      E = [nx * halfH * aspect, ny * halfH, 0];
    }
    var W = halfH * aspect, H = halfH;
    var pts = [
      // from lower-left, sweeping under the copy
      [[-W - 1.5, -H * 0.95, -1.5], [-W * 0.45, -H * 1.05, 2.2], [E[0] - W * 0.55, E[1] - H * 0.55, 1.6], E],
      // from upper-left, arcing over
      [[-W - 1.5, H * 0.35, -3.0], [-W * 0.35, H * 0.95, -1.0], [E[0] - W * 0.45, E[1] + H * 0.7, 0.5], E],
      // from below the card
      [[E[0] - W * 0.15, -H - 1.6, 1.2], [E[0] + W * 0.05, -H * 0.75, 2.6], [E[0] + W * 0.35, E[1] - H * 0.45, 1.0], E],
      // exit: card -> top right ("to clinic shelves")
      [E, [E[0] + W * 0.25, E[1] + H * 0.35, -0.6], [E[0] + W * 0.35, H * 0.85, -1.6], [W + 1.8, H + 0.8, -2.4]]
    ];
    var o = 0;
    pts.forEach(function (rb) { rb.forEach(function (p) { C[o++] = p[0]; C[o++] = p[1]; C[o++] = p[2]; }); });
    gl.uniform3fv(U.uC, C);
  }

  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  function resize() {
    var w = cv.clientWidth, h = cv.clientHeight;
    if (!w || !h) return;
    cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
    gl.viewport(0, 0, cv.width, cv.height);
    aspect = w / h;
    gl.uniformMatrix4fv(U.uP, false, persp(FOV, aspect, 0.1, 60));
    gl.uniform1f(U.uDpr, dpr);
    gl.uniform1f(U.uH, Math.min(1.25, Math.max(0.7, h / 860)));
    setCurves();
  }

  // input
  var mx = 0, my = 0, cx = 0, cy = 0, scroll = 0, pmx = 99, pmy = 99, pms = 0;
  if (!reduce) {
    hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      mx = ((e.clientX - r.left) / r.width - 0.5); my = ((e.clientY - r.top) / r.height - 0.5);
    });
    hero.addEventListener('pointerleave', function () { mx = 0; my = 0; });
  }
  window.addEventListener('scroll', function () {
    var r = hero.getBoundingClientRect();
    scroll = Math.min(1, Math.max(0, -r.top / Math.max(1, r.height)));
  }, { passive: true });

  var visible = true, raf = 0, t0 = performance.now(), last = t0, time = 0;
  function frame(now) {
    raf = 0;
    var dt = Math.min(0.05, Math.max(0, (now - last) / 1000)); last = now;
    time += dt * (1 + scroll * 2.5);
    cx += (mx - cx) * 0.05; cy += (my - cy) * 0.05;
    gl.uniform1f(U.uT, time);
    gl.uniformMatrix4fv(U.uV, false, view(cy * 0.12 - scroll * 0.25, cx * 0.18, scroll * 1.2));
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    // pointer -> world position on the z=0 plane, strength from pointer speed
    var S = window.NV && NV.sense, inside = S && S.px >= 0;
    if (inside) {
      var hr = cv.getBoundingClientRect();
      inside = S.py >= hr.top && S.py <= hr.bottom;
      var wx = ((S.px - hr.left) / hr.width * 2 - 1) * halfH * aspect, wy = (1 - (S.py - hr.top) / hr.height * 2) * halfH;
      pmx += (wx - pmx) * 0.2; pmy += (wy - pmy) * 0.2;
    }
    var ms = inside ? 0.18 + Math.min(1, S.pv / 1800) : 0;
    pms += (ms - pms) * (ms > pms ? 0.25 : 0.04);
    gl.uniform2f(U.uM, pmx, pmy); gl.uniform1f(U.uMS, pms);
    gl.drawArrays(gl.POINTS, 0, (S && S.lite) ? Math.round(n * 0.45) : n);
    if (!reduce && visible) raf = requestAnimationFrame(frame);
  }
  function kick() { if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); } }

  resize();
  time = 8; // start mid-flow so ribbons are already populated
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; if (visible) kick(); }).observe(hero);
  }
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { resize(); kick(); }, 120); });
  // card position settles after fonts / intro — re-anchor a few times
  [400, 1200, 2600].forEach(function (ms) { setTimeout(function () { setCurves(); kick(); }, ms); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { resize(); kick(); });
  kick();
  requestAnimationFrame(function () { cv.classList.add('is-live'); });
})();
