# Daily Python Practice Workflow (`tools/problem_bank.py`)

`520+easy_problem.md` ফাইলে থাকা ৫২০টি Python প্রবলেম দ্রুত খুঁজে বের করতে, প্রতিদিন র‍্যান্ডম প্র্যাকটিস করতে এবং JSON ফরম্যাটে এক্সপোর্ট করতে `tools/problem_bank.py` ব্যবহার করা যাবে (কোনো এক্সটার্নাল প্যাকেজ ছাড়াই শুধু Python 3 stdlib)।

## Quick Commands

```bash
# সব সেকশনের (A-H) পরিসংখ্যান দেখুন
python3 tools/problem_bank.py --stats

# নির্দিষ্ট সেকশনের (যেমন B: Conditions) প্রথম ১০টি প্রবলেম দেখুন
python3 tools/problem_bank.py --section B --limit 10

# নির্দিষ্ট নম্বরের প্রবলেম দেখুন (১ থেকে ৫২০)
python3 tools/problem_bank.py --get 42

# বাংলা বা ইংরেজি কীওয়ার্ড দিয়ে প্রবলেম খুঁজুন
python3 tools/problem_bank.py --search "VAT"
python3 tools/problem_bank.py --search "যোগফল"

# আজকের প্র্যাকটিসের জন্য র‍্যান্ডম প্রবলেম বাছাই করুন
python3 tools/problem_bank.py --random
python3 tools/problem_bank.py --random --section F --seed 2026

# সম্পূর্ণ ৫২০টি প্রবলেম UTF-8 JSON হিসেবে এক্সপোর্ট করুন
python3 tools/problem_bank.py --export-json out/problems_520.json
```

## Running Automated Tests

```bash
python3 -m unittest tests/test_problem_bank.py -v
```
