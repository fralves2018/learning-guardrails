# Try the skills in Codex

For automatic project-local discovery, copy the desired [skill folders](../../README.md#how-it-works) into `.agents/skills` in your preview checkout. The steps below apply to that checkout. Codex also accepts an explicit request to read the skill files from their canonical paths. [Codex skill discovery and invocation](https://learn.chatgpt.com/docs/build-skills)

## Windows PowerShell

Run the following from the root of the preview checkout.

```powershell
$skillDirectory = Join-Path (Get-Location).Path '.agents/skills'
New-Item -ItemType Directory -Path $skillDirectory -Force | Out-Null

foreach ($skill in 'cognitive-guardian', 'adaptive-tutor', 'knowledge-tracker', 'delegation-controller') {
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
for skill in cognitive-guardian adaptive-tutor knowledge-tracker delegation-controller; do
  if [ -e ".agents/skills/$skill" ] || [ -L ".agents/skills/$skill" ]; then
    printf 'Already present: .agents/skills/%s. Check its version before use.\n' "$skill"
  else
    cp -R "skills/$skill" ".agents/skills/$skill"
  fi
done
```

## Project routing

The complete preview checkout includes AGENTS.md with routing instructions for all four skills. Keep that file and the source skills in place when testing project routing. Installing just a standalone folder makes it discoverable but does not guarantee automatic selection. For predictable invocation use `$cognitive-guardian`, `$adaptive-tutor`, `$knowledge-tracker` or `$delegation-controller`.

## Check discovery and behavior

1. Confirm each selected folder contains `SKILL.md` and `references/shared.md`. Open a new Codex session in this checkout.
2. In the CLI or IDE, use the skill picker if available. In chat you can explicitly ask Codex to use `cognitive-guardian` and, for guided practice, `adaptive-tutor`.
3. Try one direct prompt and one guided-practice prompt from the [README](../../README.md#try-it). Check that the first gives the requested result and the second leaves you a step to try.
4. The commands skip existing files and folders. When upgrading, review local changes and refresh each complete folder. Older sibling copies of `shared.md` are unused by the new skills. The files under `skills/` are the reference copies.

## Text-only use

If installation is unavailable, paste [universal.txt](../../prompts/universal.txt) with your request into a new conversation. Text prompts guide a conversation and do not install skills in the discovery catalog.
