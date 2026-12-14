#!/usr/bin/env bash
# ============================================================
# قالب: سؤال موديل لغوي محلي (Ollama) وطباعة الإجابة
#
# التثبيت:
#   1) نزّل Ollama من https://github.com/ollama/ollama
#   2) شغّل السيرفر:  ollama serve
#   3) نزّل موديل صغير:  ollama pull llama3.2
#   4) عايز تشوف اللي عندك:  ollama list
#
# الاستخدام:
#   ./ollama_prompt.sh prompt.txt
#   MODEL=qwen2.5 ./ollama_prompt.sh prompt.txt    # موديل تاني
#
# ليه بنستخدم jq؟ عشان النص العربي فيه علامات تنصيص وأسطر جديدة،
# وjq بيبني الـJSON صح بدل ما نكتبه بإيدينا ونغلط.
# ============================================================
set -euo pipefail

PROMPT_FILE="${1:?اكتب مسار ملف فيه السؤال: ./ollama_prompt.sh prompt.txt}"
MODEL="${MODEL:-llama3.2}"

jq -n --arg m "$MODEL" --arg p "$(cat "$PROMPT_FILE")" \
  '{model: $m, prompt: $p, stream: false}' \
| curl -s http://localhost:11434/api/generate -d @- \
| jq -r '.response'
