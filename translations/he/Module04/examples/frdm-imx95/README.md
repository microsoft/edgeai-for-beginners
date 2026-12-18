# מעבדה אופציונלית: הרצת מודלי שפה מכומתים על NXP FRDM-i.MX95

במעבדה האופציונלית הזו משתמשים ב-NXP FRDM-i.MX95 כדי למדוד הסקה מקומית במערכת משובצת
עם Linux. כל מסלול פועל בנפרד, כך שאפשר להשלים כל אחד מהם.
התוצאות מבוססות על מדידות שנאספו מלוח פיזי. ההגדרות ודוגמאות ההרצה במדריך זה הן הוראות לשחזור.
ההוראות המלאות לא הורצו מחדש
על הלוח.

- **מסלול א׳** בונה את llama.cpp ומריץ GGUF של Qwen2.5-0.5B-Instruct במעבד ARM64.
  תמדדו עיבוד הנחיות, יצירת טקסט וזיכרון התהליך.
- **מסלול ב׳** מריץ את אותו מודל ONNX ארוז Danube-500M-q8 ואת אותה קבוצת שאלות
  פעמיים ב-NXP eIQ GenAI Flow. תשוו בין הגדרות המעבד לבין הגדרות ספק
  הביצוע Neutron.

המעבדה הזו, שנתרמה על ידי הקהילה, מיישמת את [הבחירות של כימות ופורמט מודל](../../01.Introduce.md)
ואת [תהליך הבנייה וההרצה של llama.cpp](../../02.Llamacpp.md) ב-Linux משובץ.
שיעור ה- [Olive](../../03.MicrosoftOlive.md) עוסק באופטימיזציה של ONNX ובבחירת ספק. המעבדה הזו מתחילה במודל שכבר נארז על ידי NXP. השתמשו ב-
שיעור סינתזת תהליך העבודה
[כדי לקשר את המדידות](../../06.workflow-synthesis.md) לדרישות שלכם לגבי השהיה, תפוקה וזיכרון.
לדרישות שלכם לגבי השהיה, תפוקה וזיכרון.

![שני עומסי עבודה של הסקה על FRDM-i.MX95 אחד. llama.cpp מריץ Q4_K_M GGUF על מעבד ARM64. eIQ GenAI Flow מריץ מודל ONNX ארוז q8, כאשר נבחר ספק הביצוע CPU או Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## דרישות מקדימות מהלוח והגדרות שנרשמו

התחילו עם FRDM-i.MX95 שמריץ NXP Linux וניתן לגשת אליו דרך מעטפת פקודה.
השתמשו במדריך FRDM-IMX95 של NXP כדי להתקין או לאתחל חבילת תמיכה ללוח (BSP) על
לוח חדש. מסלול א׳ דורש מהדר AArch64 מסוג C/C++ ו-CMake על הלוח.
אפשר להוריד את ארכיון המקור ואת המודל לתחנת עבודה עם Linux, ואז
להעביר אותם ללוח. [מדריך תחילת העבודה עם NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| מאפיין | תצורה מתוך הערות הלוח ורישומי הביצועים של התורם |
| --- | --- |
| לוח | NXP FRDM-IMX95 rev2.0 (AArch64) |
| הפצת Linux | NXP i.MX Distro 6.18-wrynose |
| ליבה | `6.18.37-2.1.0-g6e694eda40aa` |
| זיכרון RAM ו-swap הנראים ל-Linux | 7.5 GiB RAM, ללא swap |
| Contiguous Memory Allocator (CMA) | `CmaTotal: 5177344 kB` כפי שמוצג על ידי Linux |
| התקן וקושחה של Neutron | `/dev/neutron0` קיימים, קושחה `3.2.1-0X0bcd547b` |
| ONNX Runtime של הספק | 1.24.3, מזהה ה-commit של הבנייה `2412fcb81` |

השתמשו בבדיקות הקריאה בלבד האלה כדי להשוות את הלוח שלכם להגדרות שתועדו:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### דרישות מקדימות של Neutron

NXP מתעדת תמיכה ב-LLM של Neutron עבור i.MX95 B0 עם BSP תואם,
עץ התקנים המותאם ל-Neutron, ONNX Runtime של ה-BSP ו-CMA מורחב.
הגדרות ה-DTB וה-U-Boot המדויקות ששימשו להרצות המתועדות אינן ידועות.
`imx95-15x15-frdm-neutron.dtb` הוא יעד בקוד המקור של ליבת NXP התואמת.
שם היעד לבדו אינו מאפשר לזהות מה עלה באתחול הלוח. פעלו לפי
הוראות ה-BSP עבור הלוח שלכם, אם יש להפעיל את Neutron בתמונת המערכת הנוכחית.
עומסי העבודה של המעבד יכולים לפעול ללא תלות ב-Neutron.
[פתרון בעיות של NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [יעד DTB של ליבת NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## מסלול א׳: הרצת Qwen2.5-0.5B-Instruct עם llama.cpp

### הורדת המקור והמודל

בבדיקת הביצועים על הלוח נעשה שימוש בארכיון Git של llama.cpp מה-commit
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. הקובץ הבינארי שנמדד מציג
`build_commit: "unknown"` מכיוון שבארכיון אין היסטוריית Git. לארכיון המקור שנרשם יש SHA-256
. לארכיון המקור שנרשם יש SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. ארכיון
שנוצר מחדש עם גרסה אחרת של Git או של כלי הדחיסה עשוי לקבל גיבוב קובץ
שונה. [מקור llama.cpp מקובע](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

המהדורה החדשה יותר [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
מתעדת את `llama-cli` דגלים (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) ואת `llama-bench` דגלים (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) של המעבדה בהפניות שלה ל-
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
ול- [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, אבל היא לא נבדקה על הלוח והתוצאות שלה עשויות להיות שונות.

מודל קטן שעבר התאמה להוראות שומר על דרישות צנועות לדיסק ול-RAM עבור
התרגיל במעבד. Q4_K_M משתמש בכימות של 4 סיביות עבור משקולות רבות ובדיוק גבוה יותר עבור טנסורים נבחרים. גודל ה-GGUF הוא 491,400,032 בתים. בדיקת הביצועים
מדווחת על 630,167,424 פרמטרים ועל
של 485,452,288 `model_size` בתים, הכולל את נתוני הטנסורים. גודל הקובץ וזיכרון התהליך משקפים דברים
שונים, כולל מטא-נתונים של המודל בדיסק והקצאות זמן ריצה
בזיכרון.
בזיכרון.

קובץ ה-GGUF שנבדק מקומית מזוהה באמצעות SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
הורדת Qwen המקובעת מפרסמת את אותו SHA-256 ואת אותו מספר בתים. המפיץ
המקורי ונתיב ההורדה של העותק שעל הלוח עדיין לא אומתו.
[מטא-נתונים של קובץ Qwen המקובע](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

פקודות ההשגה האלה יוצרות מחדש את ארכיון המקור ומורידות את המודל התואם
לסכום הביקורת. הריצו אותן בתחנת עבודה עם Linux, ואז העתיקו את
`llama-source.tar.gz` ואת קובץ ה-GGUF אל `$HOME/imx95-lab` על הלוח.

```bash
mkdir -p "$HOME/imx95-lab"
cd "$HOME/imx95-lab"

llama_commit=4ed88da2ea2a51edc158efe0ee2a1e452d75644d
git clone --filter=blob:none --no-checkout https://github.com/ggml-org/llama.cpp.git llama-git
git -C llama-git archive --format=tar.gz "$llama_commit" > llama-source.tar.gz

model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_revision=872f8a96064a1242ac3a3359cad77c3042548405
gguf_repo=https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
curl --fail --location --output "$model" "$gguf_repo/resolve/$gguf_revision/$model"
```

### אימות המודל ובניית llama.cpp

על הלוח, אמתו את קובץ ה-GGUF שהורדתם או העברתם. המשיכו לאחר ש-
`sha256sum` מדווח `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

הפקודות שלהלן מגדירות בניית Release עבור המעבד ובונות את היעדים
`llama-cli` ואת `llama-bench` . אלה שלבים לשחזור המבוססים על
המקור המקובע. הפקודה המקורית ששימשה לבנייה לא הייתה זמינה.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### הרצת הנחיה לדוגמה

השתמשו באותה מעטפת ובאותה ספריית עבודה עבור שאר הפקודות במסלול א׳.
זוהי בדיקת עשן להמחשה עבור ה-CLI המקובע. התוצאות שנאספו
מקורן ב- `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### מדידת תפוקה

תמליל בדיקת הביצועים של התורם מתעד
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, כאשר
`<local GGUF>` מייצג את נתיב המודל בלוח. הדוגמה הניתנת להרצה שלהלן
משתמשת באותן אפשרויות עם נתיבי המעבדה. בדיקות ההנחיה בת 128 הטוקנים והיצירה בת 64 הטוקנים הן שלבים נפרדים, שכל אחד מהם הורץ חמש פעמים בארבעה נימים.
בדיקות היצירה בת 64 הטוקנים הן שלבים נפרדים, שכל אחד מהם הורץ חמש פעמים בארבעה נימים. [תיעוד llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| שלב | ממוצע טוקנים/לשנייה | סטיית תקן, טוקנים/לשנייה |
| --- | ---: | ---: |
| עיבוד הנחיה, 128 טוקנים | 18.389055 | 0.004735 |
| יצירה, 64 טוקנים | 11.970925 | 0.003726 |

ההרצה דיווחה על שימוש במעבד. כל ערך הוא ממוצע של חמש חזרות
של הבדיקה המתאימה. סטיית התקן מתארת את מידת השונות בין חמשת הקצבים.
שלבי בדיקת הביצועים האלה אינם כוללים מדידת זמן אינטראקטיבית עד להפקת הטוקן הראשון
. [קובץ JSON של התפוקה](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### מדידת זיכרון התהליך

בהרצה נפרדת על הלוח תועדה חזרה אחת לכל שלב ונדגמו `VmHWM` דגימות.
לולאת הסריקה ומרווח הזמן של 0.2 שניות שלהלן הם שחזור. הלולאה והמרווח
המקוריים לא אומתו. `VmHWM` הוא גודל קבוצת העבודה (RSS) המרבי של התהליך עד כה. Linux מכנה זאת
ומדווח על כך ביחידות של `kB` 1,024 בתים
KiB (KiB).

```bash
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 1 -o json \
  > my-results/qwen2.5-0.5b-llama-memory-run.json &
bench_pid=$!

while kill -0 "$bench_pid" 2>/dev/null; do
  awk '/^VmHWM:/ { print $2 }' "/proc/$bench_pid/status" 2>/dev/null || break
  sleep 0.2
done > my-results/qwen2.5-0.5b-llama-memory-kib.txt

wait "$bench_pid" && awk '
  { if ($1 > peak) peak = $1 }
  END {
    if (NR == 0) exit 1
    printf "Maximum observed VmHWM: %d KiB (%.2f MiB)\n", peak, peak / 1024
  }' my-results/qwen2.5-0.5b-llama-memory-kib.txt
```

הדגימה הגבוהה ביותר שנרשמה הייתה **758,624 KiB (740.84 MiB)**. הדגימה מסתיימת
כשהתהליך יוצא, לכן דווחו על הערך המרבי שראיתם. הפונקציה של הלוח
`/usr/bin/time -v` החזירה אפס עבור RSS בתמונת מערכת זו, והתוצאה הזו משתמשת ב-
דגימות `/proc` דגימות.
[קובץ JSON של הרצת הזיכרון](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [דגימות VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## מסלול ב׳: השוואת ביצועים של מודל Danube-500M-q8 הארוז של NXP

### בדיקת סביבת הספק

התקינו את NXP eIQ GenAI Flow ואת מודל Danube-500M-q8 הארוז שלו לפי
הוראות הספק עבור ה-BSP שלכם. NXP מספקת את אותו מודל ONNX ארוז מסוג INT8
עבור שתי ההגדרות. המהדורה הציבורית המקושרת היא הפניה להגדרה.
גרסת החבילה וסכום הביקורת של המודל המוצפן מתוך
ההרצות המתועדות אינם ידועים. התקנה חדשה לא אומתה עבור המעבדה הזו.
[מדריך ההתקנה של NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

הריצו את בדיקות הקדם מתוך ספריית ההדגמה שהותקנה. אם
התקנתם באמצעות `./install.sh --venv`, הריצו תחילה את `source ./venv/bin/activate`.
בהתקנת ברירת המחדל הכלל-מערכתית, הריצו את הבדיקות ישירות. אם
בחרתם גרסת Python באמצעות `--python`, השתמשו במפרש הזה עבור בדיקת
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

התורם דיווח על שניהם: `CPUExecutionProvider` ו-
`NeutronExecutionProvider` בסביבת הספק. עבור הרצת Neutron,
השתמשו ב-ONNX Runtime שסופק עם ה-BSP ובדקו שהוא חושף את הספק.
[פתרון בעיות של סביבת זמן הריצה ב-NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### הרצת אותן שאלות עם שני הספקים

בדקו את קובץ השאלות שנבחר על ידי `benchmark_questions_file` ב-eIQ GenAI
Flow של `config.py`. אם הקובץ המותקן שונה, הגדירו את ההגדרה הזו כך שתצביע לעותק מקומי של הקובץ המקובע עבור שתי ההרצות. שני היומנים שנאספו תאמו לקובץ המקובע מבחינת נוסח השאלות וסדרן.
עותק של הקובץ המקובע עבור שתי ההרצות. שני היומנים שנאספו תאמו לקובץ המקובע מבחינת נוסח השאלות וסדרן.
הקובץ מבחינת נוסח השאלות וסדרן. [קבוצת 20 השאלות המקובעת](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

הריצו את הפקודות בנפרד באותה סביבה. `-i keyb` בוחר במצב
קלט מהמקלדת, `--output-mode text` בוחר בפלט טקסט, `-m` בוחר במודל, ו-
`-b` מריץ את קובץ השאלות באופן אוטומטי. `--use-neutron` מבקש את ספק
Neutron בהרצה השנייה. יצירה מועשרת באחזור (RAG),
דיבור לטקסט וטקסט לדיבור כבויים בשתי ההרצות.

לתורם יש תמליל של אפשרויות ה-CLI עבור שתי ההרצות, כולל
`--use-neutron` עבור הרצת Neutron. הדוחות שנשמרו בארכיון מאשרים את ההגדרות
ואת הספקים שנבחרו. שורות המעטפת שלהלן הן דוגמאות לשחזור
שחוברו מתוך ההגדרות האלה ומתחביר ה-CLI המתועד של NXP. [מצב בדיקת הביצועים של NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [אפשרות NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

כל הרצה יוצרת קובץ JSON מסכם ויומן מפורט. בדקו את השדה ביומן
`Actual ORT Execution Providers` עבור `CPUExecutionProvider` בהרצה הראשונה
ו- `NeutronExecutionProvider` בהרצה השנייה. ההרצות המתועדות תאמו גם ב-
בקלט ובמספר הטוקנים שנוצרו עבור כל שאלה. מספרי התשובות מודדים השלמה. איכות הפלט לא הוערכה.
איכות הפלט לא הוערכה.

### תוצאות Danube שנרשמו

זמן עד לטוקן הראשון (TTFT) הוא הזמן מתחילת בקשת LLM ועד לקבלת
הטוקן הראשון שנוצר. קצב היצירה של הספק מחלק את מספר טוקני הפלט בזמן העיבוד לאחר TTFT. זמן עיבוד ה-LLM מכסה את כל התשובה, כולל TTFT. האתחול הוא הזמן הנדרש להכנת ה-LLM לפני
הרצת השאלות. זיכרון המערכת הממוצע מכסה את הלוח כולו, כולל
מערכת ההפעלה ותהליכים אחרים שפועלים.
מערכת ההפעלה ותהליכים אחרים שפועלים.
מערכת ההפעלה ותהליכים אחרים שפועלים.

| מדד | הגדרת CPU | הגדרת Neutron |
| --- | ---: | ---: |
| תשובות שהושלמו | 20/20 | 20/20 |
| TTFT ממוצע | 0.37 s | 0.19 s |
| קצב יצירה ממוצע | 10.54 טוקנים/לשנייה | 14.08 טוקנים/לשנייה |
| זמן עיבוד LLM ממוצע לשאלה | 9.37 s | 6.95 s |
| זמן אתחול LLM | 37.51 s | 221.14 s |
| זיכרון מערכת ממוצע בשימוש (MB כפי שדווח על ידי NXP) | 2,269.86 | 4,118.57 |

תיקיית התוצאות מכילה חמישה קבצים שהועתקו מהמדידות המקוריות
וקובץ JSON אחד שנגזר מהן לכל שאלה. ה- [סיכום CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
ו- [סיכום Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) משמרים את פלט ה-
JSON של הספק. ה- [נתונים הנגזרים לכל שאלה](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
מתעדים את מספרי טוקני הקלט והפלט, זמן העיבוד, קצב היצירה
ו-TTFT מהיומנים השניים, לפי סדר קובץ השאלות המקובע.

### היקף הראיות שנאספו

היומנים מאשרים אילו ספקים נבחרו על ידי היישום בשתי ההרצות המתועדות.
ארכיון הבנצ'מרק אינו מאמת את מיקום כל אופרטור בנפרד,
את פעילות ה־NPU העצמאית או את פרטי הקצאת הזיכרון בעת ההפעלה. השאלות שנקבעו מראש
והגרסה המתועדת של ONNX Runtime מזהות את עומס העבודה ואת סביבת הריצה. כדי לחזור על
ההתקנה המדויקת נדרשים גם גרסת חבילת הספק
וסכום הביקורת של המודל המוצפן.

## פירוש התוצאות

- בהרצות Danube התואמות, הגדרת Neutron הציגה TTFT ממוצע נמוך יותר וקצב יצירת טקסט ממוצע גבוה יותר,
  לצד אתחול ממושך יותר ושימוש ממוצע גבוה יותר בזיכרון המערכת.
  התצפיות האלה מבוססות על הרצה אחת לכל הגדרה. בעת תכנון אפליקציה אינטראקטיבית, שקלו את עלות האתחול
  בנפרד מההשהיה לכל שאלה.
- השוו קצבי תפוקה רק בין שתי ההגדרות האלה של Danube. השלבים של llama.cpp
  משתמשים במודל, בפורמט קוונטיזציה, בסביבת ריצה ובעומס עבודה שונים.
  גם ממוצע הזיכרון של המערכת כולה עבור Danube וגם שיא הזיכרון שנדגם עבור התהליך של llama.cpp
  מודדים דברים שונים.

## תרגיל אופציונלי במחשב המארח: המרת Qwen ל־ Q4_K_M

דוגמת ההמרה הזו, המבוססת על המקור upstream, מיועדת לתחנת עבודה של Linux.
ההמרה לא בוצעה מקצה לקצה עבור המעבדה הזו. הבנצ'מרק שנאסף משתמש
בקובץ GGUF שנבדק מקומית ומזוהה באמצעות SHA-256 שלמעלה. הכינו את המשקולות של Qwen עם הגרסה הקבועה,
התקינו את התלויות להמרה ובנו `llama-quantize` מתוך
קוד המקור של llama.cpp בגרסה הקבועה, לפי המדריך שלו. הריצו את הפקודות מתוך
תיקיית עץ המקור.
[משקולות Qwen בגרסה קבועה](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [מדריך ההמרה של llama.cpp בגרסה קבועה](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

אם תנסו זאת בלוח שלכם, השתמשו בסכום הביקורת ובמדידות של הקובץ החדש עצמו.

[חזרה למודול 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->