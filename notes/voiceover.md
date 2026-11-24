# Same sentence, half a second of silence. Where would you put it?

ZhangShixing0 · AI grad student · Tool experiment

I used Piper to read a sentence aloud in Mandarin, then used Vosk to transcribe it. The same line gave me two things to listen for: what a pause does to the instruction, and which words the recognizer actually hears.

Imagine a student who has just missed a math problem and is reaching for the worked solution. I want to send them a voice message.

> 先别看解析，试着说清楚，自己是从哪一步开始没有思路的。
>
> “Hold off on reading the solution. See if you can put it into words. Which step first left you stuck?”

Both clips use the same synthesized Mandarin speech. I added half a second of silence to each, in a different place. Which one would you send?

**[Listen to A · WAV](audio/a.wav?raw=1) · [Listen to B · WAV](audio/b.wav?raw=1)**

<details>
<summary><strong>Reveal the pauses and which clip I'd send</strong></summary>

- **A**　先别看解析，**〔停半秒〕** 试着说清楚，自己是从哪一步开始没有思路的。<br>
  The pause comes just after “Hold off on reading the solution.”
- **B**　先别看解析，试着说清楚，**〔停半秒〕** 自己是从哪一步开始没有思路的。<br>
  The pause comes just after “See if you can put it into words.”

If the student is reaching for the answer, I'd send A. The pause gives them half a second to stop. If they've already closed the answer book and all they've said is “I can't do it,” I'd send B. It gives “try to explain” a moment to land before I ask which step tripped them up.

Next time I listen to a voiceover, I'll ask what I want the listener to do. That gives me a reason to keep one pause over the other.

</details>

## Why listen when the tool already has 22 tests?

My voiceover tool checks the script against its segments. It checks the order, the allowed pause lengths, and whether a preview I approved was later swapped out. A and B have the same words and the same amount of added silence. Choosing between them still depends on what the student is doing when the message arrives.

I reran all 22 tests in this revision. All passed: 11 cover the audio workflow, six cover segmentation, and five cover the read-aloud plan. The audio workflow tests use synthetic test signals. I checked the waveforms of A and B separately. [Revision and test code](https://github.com/ZhangShixing0/generate-zhang-voiceover/tree/dd0ff60f3dcd6ce8c46e914b5af45cf09d7f3e1e/scripts)

## How I made the two clips

I split the Mandarin sentence at its two commas and synthesized the three pieces with Piper's Chaowen voice. Both clips reuse the same recordings. In A, I inserted half a second of silence at 1.47 seconds. In B, I inserted it at 2.97 seconds. Both files are 6.41 seconds long, mono, at 22,050 Hz. Once I removed the 11,025 added zero samples from each, the remaining waveforms matched sample for sample.

One word made me go back and listen again. Vosk transcribed 思路 (“line of thought”) as 愤怒 (“anger”) in both clips. If you also had trouble hearing it, I'd record the last part again. Moving the pause won't make that word any clearer.

To try your own speech recognizer, download A and transcribe it without looking at the script. What word does it put after 没有 (“no”)? This sample lets us compare outputs for one sentence. To compare the tools' accuracy, we'd need more recordings. [Piper speech synthesis](https://github.com/OHF-Voice/piper1-gpl) · [Vosk speech recognition](https://alphacephei.com/vosk/)

I used Piper's `zh_CN-chaowen-medium` voice. Its Chinese training data is listed by OHF-Voice under CC0. The base model for this version used recordings by Cori Samuel (reader 92) from the Hi-Fi Multi-Speaker English TTS Dataset, licensed under CC BY 4.0. I synthesized the Mandarin sentence for this experiment and edited the pauses. [Model card for this revision](https://huggingface.co/rhasspy/piper-voices/blob/cf910fb59f1d79ab3b625a63993a108751c6c25d/zh/zh_CN/chaowen/medium/MODEL_CARD) · [Hi-Fi TTS](https://www.openslr.org/109/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The sentence comes from the second paragraph of the voiceover project's public example. To verify the clips, run `python verify_pause.py` from the directory containing this note. It finds a long enough silent stretch in each clip, removes half a second from each, and compares the remaining samples. [Original script](https://github.com/ZhangShixing0/generate-zhang-voiceover/blob/dd0ff60f3dcd6ce8c46e914b5af45cf09d7f3e1e/examples/voiceover.txt) · [Verification script](verify_pause.py)

I also tried rephrasing the same task in my own Skill Center to see if it would still find an installed tool. [See the prompts and results](skill-match.md)

[Back to my profile](../README.md)
