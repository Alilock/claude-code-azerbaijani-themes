import { exp, length, picture, pointers, shader, smoothstep, vec4 } from 'claude-code/shader'

// One pale ring on the water for each press on the bare backdrop, gone within a second.
const ring = picture(p => {
  let a = 0
  for (const f of pointers) {
    if (f.down === 1 && f.over === 0 && f.age < 1) {
      const d = length(p.point - f.at) - 18 - f.age * 150
      a += exp(-d * d / 60) * smoothstep(1, 0, f.age) * 0.4
    }
  }
  return vec4(0.96 * a, 0.93 * a, 0.8 * a, a)
})

export default shader({ fps: 30, passes: [ring] })
