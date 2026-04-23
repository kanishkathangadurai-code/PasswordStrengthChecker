# 🔐 Password Strength Checker

A **Security Validation Tool** that analyzes password strength using rule-based scoring. Built with Python (CLI) + HTML/CSS/JS (Web UI) — zero external dependencies.

![Python](https://img.shields.io/badge/Python-3.7%2B-blue?style=flat-square&logo=python)
![No Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🌟 Features

- ✅ 5-rule heuristic scoring system
- ✅ Real-time password strength meter
- ✅ Specific improvement suggestions
- ✅ Python CLI + Web UI (one HTML file)
- ✅ 16 unit tests

---

## 📁 Project Structure

```
password-strength-checker/
├── checker.py           # Core Python CLI tool
├── test_checker.py      # 16 unit tests
├── index.html           # Web UI (open in browser)
├── requirements.txt     # No dependencies!
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

```bash
# Clone
git clone https://github.com/YOUR_USERNAME/password-strength-checker.git
cd password-strength-checker

# Run CLI
python checker.py

# Or pass a password directly
python checker.py "MyPassword@123"

# Web UI — just open index.html in browser
```

---

## 🔍 Scoring Logic

| Rule | Condition | Points |
|------|-----------|--------|
| Length | ≥ 8 characters | +1 |
| Uppercase | Contains A–Z | +1 |
| Lowercase | Contains a–z | +1 |
| Number | Contains 0–9 | +1 |
| Symbol | Contains @#$%... | +1 |

**Verdict:**

| Score | Verdict |
|-------|---------|
| 0–2 | 🔴 Weak |
| 3–4 | 🟡 Medium |
| 5 + length ≥ 12 | 🟢 Very Strong |
| 5 | 🟢 Strong |

---

## 🧪 Run Tests

```bash
python test_checker.py
# 16/16 tests pass
```

---

## 🧠 Security Concepts Covered

- Password Entropy & Complexity
- Rule-based Heuristic Scoring
- Input Validation
- Security Feedback UX

---

## 📄 License

MIT License

---

**Your Name** · [GitHub](https://github.com/YOUR_USERNAME)
