// Author: Thi Sử Hùng Ca
// License: MIT
// Description: A drop falls, strikes the picture, and the ripples bend the old picture and open the new one from the point of impact

// Where the drop lands (0..1, y up)
uniform vec2 center; // = vec2(0.5, 0.45)
// Where the drop starts falling, height (0..1, y up)
uniform float top; // = 0.62
// Part of the transition spent falling
uniform float fall; // = 0.30
// Radius of the drop
uniform float size; // = 0.014
// How much the ripples bend the picture
uniform float bend; // = 0.030

vec4 transition(vec2 uv) {
  vec2 asp = vec2(ratio, 1.0);
  float a = clamp(progress / fall, 0.0, 1.0);
  float b = clamp((progress - fall) / (1.0 - fall), 0.0, 1.0);
  if (b <= 0.0) {
    vec2 c = vec2(center.x, mix(top, center.y, a * a));
    vec2 p = (uv - c) * asp / (size * smoothstep(0.0, 0.18, a));
    float stretch = 1.0 + 0.55 * a;
    p.y /= stretch;
    float up = max(p.y, 0.0);
    p.x *= 1.0 + up * up * 1.1;
    float r = length(p);
    vec4 old = getFromColor(uv);
    if (r > 1.25) return old;
    float m = smoothstep(1.08, 0.94, r);
    float h = sqrt(max(1.0 - r * r, 0.0));
    vec3 lens = getFromColor(c - (uv - c) * 2.4).rgb;
    vec3 col = lens * (0.75 + 0.45 * (1.0 - h)) + vec3(1.0, 0.90, 0.72) * (0.9 * smoothstep(0.34, 0.05, length(p - vec2(-0.32, 0.36))) + 0.30 * smoothstep(0.75, 1.0, r) * step(p.y, 0.0));
    return vec4(mix(old.rgb, col, m), 1.0);
  }
  vec2 d = (uv - center) * asp;
  float dist = length(d);
  vec2 dir = d / max(dist, 1e-4) / asp;
  float eb = pow(b, 1.35);
  float front = eb * 1.45;
  float age = front - dist;
  float env = smoothstep(0.0, 0.03, age) * exp(-age * 4.2) * smoothstep(0.0, 0.16, dist) * (1.0 - smoothstep(0.72, 1.0, b)) * smoothstep(0.0, 0.06, b);
  float wave = sin(age * 62.0) * env;
  float slope = cos(age * 62.0) * env;
  vec2 q = uv + dir * wave * bend;
  float open = front * 0.86 - 0.10;
  float edge = 0.05 + 0.06 * b;
  float m = smoothstep(open + edge * 0.2, open - edge, dist + wave * 0.03);
  if (b > 0.985) m = max(m, smoothstep(0.985, 1.0, b));
  vec3 col = mix(getFromColor(clamp(q, 0.002, 0.998)).rgb, getToColor(clamp(mix(q, uv, smoothstep(0.6, 1.0, b)), 0.002, 0.998)).rgb, m);
  float light = slope * dot(normalize(d + 1e-5), normalize(vec2(-0.5, 0.85)));
  col += (col * 0.9 + 0.05) * light * 0.75;
  return vec4(max(col, 0.0), 1.0);
}
