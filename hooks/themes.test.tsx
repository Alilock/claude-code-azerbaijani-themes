import { expect, test } from 'claude-code/testing'
const setup = (on: any, stored?: string) => {
  const s: any = { looks: [], store: { theme: stored }, asked: 0 }
  on('theme.set', (_: any, e: any) => { s.looks.push(e); return { value: { isDrawn: true, requestId: 'b' } } })
  on('store.get', (_: any, e: any) => ({ value: s.store[e.key] }))
  on('store.set', (_: any, e: any) => { s.store[e.key] = e.value; return { value: undefined } })
  on('command.register', () => ({ value: { command: 'backdrop' } }))
  on('tool.call', (_: any, e: any) => { s.asked++; if (s.dismiss) return { deny: 'dismissed' }; return { result: { questions: e.questions, answers: { 'Which theme?': s.answer ?? 'Daryanur' } } } })
  on('session.start', (_: any, e: any) => ({ cwd: e.cwd }))
  return s
}
const scene = (l: any) => JSON.stringify(l).match(/"scene":"(\w+)"/)?.[1]
const start = ($: any) => $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
test('Daryanur is the default', async ($, on) => { const s = setup(on); await start($); expect(scene(s.looks.at(-1))).toBe('daryanur') })
test('a stored choice opens', async ($, on) => { const s = setup(on, 'Axşam'); await start($); expect(scene(s.looks.at(-1))).toBe('axsam'); expect(Object.keys(s.looks.at(-1)).sort().join()).toBe('backdrop,colors,sound,style'); expect(s.looks.length).toBe(1) })
test('/backdrop axsam switches and remembers', async ($, on) => {
  const s = setup(on); await start($)
  await $.command.run({ command: 'backdrop', args: 'axsam' } as any)
  expect(scene(s.looks.at(-1))).toBe('axsam'); expect(s.store.theme).toBe('Axşam')
})
test('/backdrop asks, and goes back', async ($, on) => {
  const s = setup(on, 'Axşam'); await start($)
  await $.command.run({ command: 'backdrop', args: '' } as any)
  expect(s.asked).toBe(1); expect(scene(s.looks.at(-1))).toBe('daryanur')
})
test('unknown name changes nothing', async ($, on) => {
  const s = setup(on); await start($); const n = s.looks.length
  const r: any = await $.command.run({ command: 'backdrop', args: 'zzz' } as any)
  expect(s.looks.length).toBe(n); expect(/stays/.test(r.text)).toBe(true)
})
test('both scenes are accepted', async ($, on) => {
  for (const [sc, want] of [['daryanur', 'Svg'], ['axsam', 'Svg']] as const) for (const surface of ['desktop', 'mobile'] as const) {
    const ui = await $.ui.mount({ plugin: 'azerbaijani-themes', component: 'Backdrop', requestId: 'b', surface, props: { scene: sc, plugin: 'azerbaijani-themes', glass: { blur: 0, opacity: 0.5 } } } as any)
    expect((await ui.find({ type: want })) !== undefined).toBe(true); await ui.unmount()
  }
})
test('dismissing changes nothing', async ($, on) => {
  const s = setup(on, 'Axşam'); s.dismiss = true; await start($); const n = s.looks.length
  const r: any = await $.command.run({ command: 'backdrop', args: '' } as any)
  expect(s.looks.length).toBe(n); expect(s.store.theme).toBe('Axşam'); expect(/stays/.test(r.text)).toBe(true)
})
test('names are found with or without Azerbaijani letters', async ($, on) => {
  const s = setup(on); await start($)
  for (const [args, want] of [['Axşam', 'axsam'], ['dəryanur', 'daryanur'], ['AXSAM', 'axsam'], ['dar', 'daryanur']] as const) {
    await $.command.run({ command: 'backdrop', args } as any); expect(scene(s.looks.at(-1))).toBe(want)
  }
})
test('a name every object has is not a theme', async ($, on) => {
  const s = setup(on); s.answer = 'toString'; await start($); const n = s.looks.length
  await $.command.run({ command: 'backdrop', args: '' } as any)
  expect(s.looks.length).toBe(n); expect(Object.values(s.store).includes('toString')).toBe(false)
})
