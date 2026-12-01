<img src="docs/border.svg" width="100%" alt="A Karabakh carpet border, knot by knot: reciprocal trefoils, hooked medallions with butas and a vine, and a running dog">

# Azerbaijani themes for Claude Code

**Daryanur**, a carpet, and **Axşam**, an evening on the Caspian, behind the chat in the Claude Code desktop app. Type `/backdrop` to change the room.

This is a buta, the curled leaf you know from paisley:

<table>
<tr>
<td>

```
.....oo...
....o..oo.
....o...oo
.....o..oo
......oooo
....ooaaoo
...oaabaao
..oaabcbao
.oaabcccbo
.oabccdcbo
.oabcdddco
.oabccdcbo
.oaabcccbo
..oaabbbao
...oaaaao.
....oooo..
.....ee...
...e.ee.e.
....eeee..
.....ee...
```

</td>
<td><img src="docs/buta.svg" height="400" alt="The same buta woven in ivory, madder, gold and indigo"></td>
</tr>
</table>

The left side is the source code. A letter is a yarn, a character is a knot. `o` and `d` are ivory, `a` madder, `b` gold, `c` indigo, `e` green. A script ties 76,160 of these knots down the right edge of your window, and then starts on the rest of it.

## Daryanur

<img src="docs/daryanur-dark.jpg" width="100%" alt="The Daryanur theme in dark mode: stepped madder lakes joined on an indigo ground, rounds of flowers between them, a narrow border on the right">

Weavers call a medallion a *göl*, a lake. In a [Daryanur](https://az.wikipedia.org/wiki/D%C9%99ryanur_xal%C3%A7as%C4%B1) the lakes follow one another down the carpet, each with a head on all four sides, on dark blue with toothed edges. This one is laid sideways, because windows are wide. The name sounds like *sea of light*; Azerbaijani Wikipedia traces it to a village, Dəryavar. [Here is one](https://commons.wikimedia.org/wiki/File:%C2%AB%D0%94%D0%B0%D1%80%D1%8F%D0%BD%D1%83%D1%80%C2%BB.jpg) from the Karabakh school, nineteenth century, with far better flowers.

The carpet dims in the middle, as if a lamp were turned down there, because you have to read on top of it.

### Read the border

Start at the window's edge and walk toward the chat. You cross three bands.

<img src="docs/band-medaxil.svg" alt="Red and indigo trefoils that interlock">

**Mədaxil.** Cover the red and you see indigo trefoils. Cover the indigo and you see red ones. Neither color is the background.

<img src="docs/band-main.svg" alt="The main border: a hooked medallion between ram's horns, rosettes and butas on a vine">

**The main border.** A hooked medallion holds an eight-pointed star. Above and below it, *qoçbuynuzu*, the ram's horn. Then a rosette with a buta on each side, then the next medallion in the other colors. A vine climbs along each side and never stops.

<img src="docs/band-running-dog.svg" alt="A wave of hooks, the running dog">

**Running dog.** The last line before the field, a wave that always breaks the same way.

The first version of this theme was only that border, twice as wide and twice as loud, beside a nearly empty field. Then someone opened the terminal panel, the panel covered the border, and there was no carpet left. So the whole window got woven, and the border learned to keep its voice down.

The border copies no particular carpet, and the lakes follow the composition and not any one piece. If you weave, and something here is wrong, please open an issue.

<img src="docs/daryanur-light.jpg" width="100%" alt="The Daryanur theme in light mode: rose lakes on ivory">

Want another motif? Move some letters in [`tools/weave.py`](tools/weave.py) and run it. Pull requests with motifs from your own region are welcome.

## Axşam

<picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/axsam-dark.jpg"><img src="docs/axsam-night.svg" width="100%" alt="The Axşam theme at night: oil derricks in lilac haze, a pale moon and its path on the water, gulls, and a flowering shore with a tree bent by the wind"></picture>

*Evening.* It is short for *Xəzərdə axşam*, a painting by [Sattar Bahlulzade](https://en.wikipedia.org/wiki/Sattar_Bahlulzade) (1909–1974). He spent days out on the Caspian among the oil rigs and painted them as if they were made of fog. No painting of his is reproduced here. These are the ones that were looked at for a long time:

- [*Xəzərdə axşam*, 1959](https://www.wikiart.org/en/sattar-bahlulzadeh/evening-above-caspian-sea-1959): derricks dissolving, gulls, low dark rocks
- [*Morning*, 1961](https://www.wikiart.org/en/sattar-bahlulzadeh/morning-1961): a high horizon, reflections that run down like wet paint
- [*Tears of Kapaz*, 1965](https://www.wikiart.org/en/sattar-bahlulzadeh/kepezs-tears-1965): a small moon, a hillside dabbed as densely as a carpet
- [*Spring Evening*, 1963](https://www.wikiart.org/en/sattar-bahlulzadeh/yaz-axsami-1963): trees that burn upward

He rarely used dark colors and [never black](https://www.azernews.az/culture/44251.html), by one account, so the night here is ultramarine. Switch your Mac to light mode and it becomes morning.

<img src="docs/axsam-light.jpg" width="100%" alt="The Axşam theme in the morning: peach and lilac light, the same derricks and shore">

Every brush stroke comes from a random number generator. Its seed is 1909, the year he was born. The tree has a seed of its own. Six were grown, and the fourth one stayed:

<img src="docs/six-trees.jpg" width="100%" alt="Six candidate trees side by side, each bent differently by the wind">

The night above is moving, slowly. In the app, click the bare water and a ring spreads out. Press the speaker in the session's title bar and you hear the sea. There is no recording in this repository: the app makes the sound from a page of numbers. One wave was first written a second too long. The engine refused it, our own fallback swallowed the error, and the sea went silent without a word. There is a test for that now.

## Install

You need the Claude desktop app with Claude Code in it. The terminal draws no themes.

In the desktop app: **+** next to the prompt box, **Plugins**, **Add marketplace** with `Alilock/claude-code-azerbaijani-themes`, then **Add plugin**.

At the prompt of a terminal session (answer `y`, then pick the user scope):

```
/plugin install azerbaijani-themes --marketplace Alilock/claude-code-azerbaijani-themes
```

From a shell:

```sh
claude plugin install azerbaijani-themes --marketplace Alilock/claude-code-azerbaijani-themes
```

Open a new session and the carpet is there. You can type the names without the Azerbaijani letters.

| Type | Get |
| --- | --- |
| `/backdrop` | a choice of the two |
| `/backdrop daryanur` | the carpet |
| `/backdrop axsam` | the sea |

Your choice is kept for the next session. To leave: `claude plugin uninstall azerbaijani-themes`.

## Before you hang it on the wall

- It keeps one thing: which theme you chose. It reads no prompts, replies or files, and sends nothing anywhere.
- It also gives the app its colors, light and dark, so it replaces any other theme mod you have on.
- In windows under 1100 points wide, the border and the shore step out of the way. A panel opened on the right can still end up over them.
- The sea moves all the time, so it costs more battery than the carpet. With Reduce Motion on, it holds still.
- It has hung on one wall so far, on one Mac. It should also draw in the mobile app, but nobody has looked.

## Credits

Made with Claude Code. `hooks/make-colors.js` and `hooks/make-colors.d.ts` are Anthropic's, copied unchanged from the plugin-authoring skill. The rest is [MIT](LICENSE).

Bahlulzade's paintings belong to their rights holders and are only linked. Look at them. They are better than this.
