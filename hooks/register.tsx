import type { EngineInterface, Register, ThemeSetArgs } from 'claude-code'

import { makeColors } from './make-colors.js'
import { AXSAM } from './axsam'
import { DARYANUR } from './daryanur'

// Indigo, madder, gold and ivory, after the Daryanur carpets.
const daryanur = makeColors({
  label: 'Daryanur',
  roles: { accent: '#4a6cab', danger: '#c0392f', success: '#4d7f58', warning: '#c08a2e', pro: '#a0527a' },
  light: {
    git: { added: '#2f7a45', removed: '#b3372f', modified: '#96660f', merged: '#7a4a9c', closed: '#a83a32', conflicting: '#9c5216', draft: '#65554d' },
    gray: {
      anchors: {
        'surface-0': '#efe4d2',
        'surface-1': '#f4ebdc',
        'surface-2': '#faf4e9',
        'text-primary': '#2b1a17',
        'text-secondary': '#4d3a34',
        'text-muted': '#5f4a42',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#141a30',
        'surface-1': '#192038',
        'surface-2': '#1e2540',
        'surface-3': '#232a46',
        'text-primary': '#f2e6d8',
        'text-secondary': '#d6c8ba',
        'text-muted': '#beb0a2',
      },
    },
  },
})

// Lilac haze, ultramarine and pale gold, after Sattar Bahlulzade's Caspian evenings. Axşam is evening.
const axsam = makeColors({
  label: 'Axşam',
  roles: { accent: '#5560c0', danger: '#c23f52', success: '#3f8a72', warning: '#c08a2e', pro: '#8a5fb5' },
  light: {
    git: { added: '#23765c', removed: '#b3354a', modified: '#8a6410', merged: '#7048a8', closed: '#a83848', conflicting: '#955016', draft: '#5a5a78' },
    gray: {
      anchors: {
        'surface-0': '#e2e4f0',
        'surface-1': '#ebecf5',
        'surface-2': '#f5f5fa',
        'text-primary': '#20224a',
        'text-secondary': '#43466c',
        'text-muted': '#54577a',
      },
    },
  },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#151c45',
        'surface-1': '#1a2250',
        'surface-2': '#20295a',
        'surface-3': '#252e60',
        'text-primary': '#eceaf5',
        'text-secondary': '#c6c7e2',
        'text-muted': '#a6a9d0',
      },
    },
  },
})

// blur 0: the picture stays sharp behind the chat. The veil keeps the words readable.
const glass = { blur: 0, opacity: 0.55 }

const LOOKS: Record<string, ThemeSetArgs> = {
  Daryanur: {
    colors: daryanur.theme,
    backdrop: { scene: 'daryanur', glass },
    style: {
      UserMessage: { color: '#f4e8d2', backgroundColor: '#641d27', borderColor: '#c9994a', borderWidth: 1, radius: 6 },
    },
  },
  Axşam: {
    colors: axsam.theme,
    backdrop: { scene: 'axsam', glass },
    style: {
      UserMessage: { color: '#f4f0e2', backgroundColor: '#3a3c80', borderColor: '#8d86c4', borderWidth: 1, radius: 14 },
    },
    sound: {
      ambience: {
        layers: [
          { wave: 'brown', drone: true, gain: 0.3, filter: { type: 'lowpass', hz: 320, to: 620 } },
          { wave: 'pink', drone: true, gain: 0.14, pan: 0.3, filter: { type: 'lowpass', hz: 700, to: 1500 }, tremolo: { hz: 0.09, depth: 0.8 } },
          { wave: 'pink', scatter: 0.09, gain: 0.12, pan: -0.4, attack: 1.2, release: 2.6, filter: { type: 'bandpass', hz: 900 } },
        ],
        reverb: 0.2,
      },
      cues: {
        done: { layers: [{ wave: 'sine', notes: ['A4', 'E5'], step: 0.22, gain: 0.22, attack: 0.02, release: 1.2 }], reverb: 0.4 },
        click: { layers: [{ wave: 'sine', notes: ['A4', 'C5', 'E5', 'A5'], gain: 0.12, attack: 0.01, release: 0.6 }], reverb: 0.4 },
      },
    },
  },
}
const FIRST = 'Daryanur'
const NAMES = Object.keys(LOOKS)
// So axsam finds Axşam, and Dəryanur finds Daryanur.
const plain = (s: string) => s.toLowerCase().replaceAll('ş', 's').replaceAll('ə', 'a')

async function wear($: EngineInterface, name: string) {
  const look = LOOKS[name] ?? LOOKS[FIRST]!
  try {
    await $.theme.set(look)
  } catch (error) {
    // An older build knows no style or sound.
    $.ui.log(String(error))
    await $.theme.set({ colors: look.colors, backdrop: look.backdrop })
  }
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    for (const line of [...daryanur.problems, ...axsam.problems].filter(p => p.startsWith("Desktop won't paint"))) {
      $.ui.toast(line)
    }
    await $.command.register({ name: 'backdrop', description: 'Switch between the carpet and the sea', argumentHint: NAMES.map(plain).join(' | ') })
    await wear($, String((await $.store.get('theme')) ?? FIRST))

    return next(e)
  })

  on('command.run', { command: 'backdrop' }, async ($, e) => {
    const typed = plain(e.args.trim())
    const name = typed
      ? NAMES.find(n => plain(n).startsWith(typed))
      : await $.ui.ask('Which theme?', NAMES).catch(() => undefined) // dismissed
    if (name === undefined || !NAMES.includes(name)) {
      return { text: `The theme stays. There is: ${NAMES.join(', ')}` }
    }
    await $.store.set('theme', name)
    await wear($, name)

    return { text: `Theme: ${name}` }
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if ((e.surface !== 'desktop' && e.surface !== 'mobile') || e.props.plugin !== 'azerbaijani-themes') {
      return next(e)
    }
    const { Shader, Svg } = $.ui.resolve(e)

    return e.props.scene === 'axsam' ? (
      <Shader module="./ripple.ts">
        <Svg source={AXSAM} alt="The Caspian on a moonlit night: derricks in lilac haze, gulls, a flowering shore" isInteractive />
      </Shader>
    ) : (
      <Svg source={DARYANUR} alt="A Daryanur carpet: stepped madder lakes joined on indigo, rounds of flowers between them" />
    )
  })
}
