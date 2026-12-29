---
name: audio-transcription-pipeline
description: "Use when transcribing recordings automatically with speaker labels and review steps."
license: MIT
---

# Audio Transcription Pipeline

## When to use

Interviews, meetings, or lectures need text versions.

## Inputs

- Audio sources
- Languages
- Speaker count
- Accuracy needs
- Privacy constraints

## Steps

1. Normalise audio levels before transcription
2. Choose engine by language and privacy requirements
3. Enable speaker diarisation where conversations matter
4. Human-proof names, numbers, and technical terms
5. Store transcripts linked to source audio with timestamps

## Output

Transcripts with speakers, timestamps, and proofing pass.

## Quality checks

- Names and numbers proofed by a human
- Timestamps align with audio
- Sensitive audio stays in approved systems

## Limits

- Transcription services process personal data
- Check privacy terms
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.
