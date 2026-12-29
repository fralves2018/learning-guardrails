# Try the skills in Codex

The canonical copies are [Cognitive Guardian](../../skills/cognitive-guardian/SKILL.md) and [Adaptive Tutor](../../skills/adaptive-tutor/SKILL.md). For automatic project-local discovery, copy [shared.md](../../skills/shared.md) and either or both skill folders into `.agents/skills` in your preview checkout. The steps below apply to that checkout. Codex also accepts an explicit request to read the skill files from their canonical paths. [Codex skill discovery and invocation](https://learn.chatgpt.com/docs/build-skills)

## Windows PowerShell

Run the following from the root of the preview checkout.

```powershell
$skillDirectory = Join-Path (Get-Location).Path '.agents/skills'
New-Item -ItemType Directory -Path $skillDirectory -Force | Out-Null

foreach ($skill in 'shared.md', 'cognitive-guardian', 'adaptive-tutor') {
    $destination = Join-Path $skillDirectory $skill
    if (Test-Path -LiteralPath $destination) {
        Write-Host "Already present: $destination. Check its version before use."
        continue
    }
    Copy-Item -LiteralPath "skills/$skill" -Destination $destination -Recurse
}
```

## Bash

Run the following from the root of the preview checkout.

```bash
mkdir -p .agents/skills
for skill in shared.md cognitive-guardian adaptive-tutor; do
  if [ -e ".agents/skills/$skill" ] || [ -L ".agents/skills/$skill" ]; then
    printf 'Already present: .agents/skills/%s. Check its version before use.\n' "$skill"
  else
    cp -R "skills/$skill" ".agents/skills/$skill"
  fi
done
```

## Check discovery and behavior

1. Confirm `.agents/skills/shared.md` and each selected `.agents/skills/<name>/SKILL.md` exist. Open a new Codex session in this checkout.
2. In the CLI or IDE, use the skill picker if available. In chat you can explicitly ask Codex to use `cognitive-guardian` and, for guided practice, `adaptive-tutor`.
3. Try one direct prompt and one guided-practice prompt from the [README](../../README.md#try-it). Check that the first gives the requested result and the second leaves you a step to try.
4. The commands skip existing files and folders. When upgrading, review local changes and refresh the skill folders and `shared.md` together. The files under `skills/` are the reference copies.
