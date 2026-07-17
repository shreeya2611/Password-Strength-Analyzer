# Password Strength Analyzer 🔐

A comprehensive Python project that analyzes and evaluates password strength based on multiple security criteria.

## Features ✨

- **Comprehensive Analysis**: Checks multiple criteria including length, character types, and pattern detection
- **Interactive Mode**: Test passwords interactively with real-time feedback
- **Batch Testing**: Analyze multiple passwords at once
- **Detailed Feedback**: Get specific recommendations to improve password strength
- **Security Database**: Detects commonly used weak passwords
- **Pattern Detection**: Identifies sequential and repeated character patterns
- **Score-Based Evaluation**: 0-100 scoring system with strength levels
- **Color-Coded Output**: Visual feedback for easy interpretation
- ## 📸 Output Screenshot

## 📸 Output Screenshot

<p align="center">
  <img src="Password_Analysis_Report.png" width="700"/>
</p>
  

## Project Structure

```
SOC Mini/
├── password_strength_analyzer.py    # Main analyzer module
├── interactive_analyzer.py           # Interactive CLI interface
├── SAMPLE_OUTPUT.txt                 # Example outputs and documentation
└── README.md                         # This file
```

## Installation

### Requirements
- Python 3.7+
- No external dependencies (uses only standard library)

### Setup
```bash
# No installation needed - just run the scripts directly
cd "SOC Mini"
```

## Usage

### 1. Run Batch Test (Default)
```bash
python password_strength_analyzer.py
```

This tests 8 predefined passwords and shows:
- Individual analysis reports for each password
- Summary statistics
- Strength distribution

**Output Example:**
```
============================================================
PASSWORD STRENGTH ANALYSIS REPORT
============================================================
Password:     **************
Length:       14 characters
Score:        95/100
Strength:     Very Strong
Timestamp:    2024-07-17 10:30:45
------------------------------------------------------------
Feedback:
  ✓ Good length (14 characters)
  ✓ Contains uppercase letters
  ✓ Contains lowercase letters
  ✓ Contains numbers
  ✓ Contains special characters
  ✓ Not a common password
============================================================
```

### 2. Run Interactive Mode
```bash
python interactive_analyzer.py
```

Interactive mode allows you to:
- Enter your own passwords to test
- Get real-time feedback
- Type `help` for password strength tips
- Type `quit` to exit

**Example Session:**
```
Enter password to analyze (or 'quit'/'help'): MyPassword123

============================================================
ANALYSIS RESULT - Strong
============================================================
Length:       13 characters
Score:        75/100
Strength:     Strong
------------------------------------------------------------
Feedback:
  ✓ Good length (13 characters)
  ✓ Contains uppercase letters
  ✓ Contains lowercase letters
  ✓ Contains numbers
  ❌ Add special characters (!@#$%^&*)
  ✓ Not a common password
============================================================
```

### 3. Run Batch Mode from Interactive
```bash
python interactive_analyzer.py --batch
```

## Scoring Criteria

| Criterion | Points | Details |
|-----------|--------|---------|
| **Length** | 20 | 8-11 (10pts), 12-15 (15pts), 16+ (20pts) |
| **Uppercase** | 15 | A-Z present |
| **Lowercase** | 15 | a-z present |
| **Digits** | 20 | 0-9 present |
| **Special Characters** | 20 | !@#$%^&* etc. present |
| **Not Common** | 10 | Not in weak password database |
| **Penalties** | -10/-5 | Sequential (abc, 123) or repeated (aaa, 111) |

## Strength Levels

| Score | Level | Status |
|-------|-------|--------|
| 0-19 | **Very Weak** | ❌ |
| 20-39 | **Weak** | ⚠️ |
| 40-59 | **Moderate** | ⚡ |
| 60-79 | **Strong** | ✓ |
| 80-100 | **Very Strong** | 🔐 |

## Tips for Strong Passwords 💡

1. **Use at least 12 characters** (minimum 8)
2. **Mix character types**: uppercase, lowercase, numbers, special chars
3. **Avoid common words**: Don't use dictionary words or names
4. **Avoid patterns**: No sequential (abc, 123) or repeated characters
5. **Make it unique**: Don't reuse passwords across sites
6. **Use passphrases**: "Tr0pic@lSunset2024!" is easier to remember than random chars
7. **Change regularly**: Update important passwords periodically

## Example Strong Passwords

| Password | Score | Notes |
|----------|-------|-------|
| `Pass123` | 15 | Too short, no special chars |
| `MyPassword123` | 75 | Good! Missing special chars |
| `SecureP@ss2024!` | 95 | Excellent! All criteria met |
| `Tr0pic@lSunset#24` | 90 | Great! Memorable and secure |

## API Usage

### Basic Usage

```python
from password_strength_analyzer import PasswordStrengthAnalyzer

analyzer = PasswordStrengthAnalyzer()
password = "MySecurePassword123!"
report = analyzer.analyze(password)

print(f"Strength: {report['strength']}")  # Output: Very Strong
print(f"Score: {report['score']}")        # Output: 95
print(f"Length: {report['length']}")      # Output: 21
```

### Report Structure

```python
{
    'password': '***...',              # Masked password
    'length': 21,                      # Character count
    'score': 95,                       # 0-100 score
    'strength': 'Very Strong',         # Strength level
    'feedback': [                      # List of feedback items
        '✓ Good length (21 characters)',
        '✓ Contains uppercase letters',
        # ... more feedback
    ],
    'timestamp': '2024-07-17 10:30:45' # When analyzed
}
```

## Security Notes 🔒

- ⚠️ **Never share your passwords** with anyone, including password analyzers
- ⚠️ **This tool runs locally** - no passwords are sent to external servers
- ✓ **Passwords are masked** in output (shown as asterisks)
- ✓ **Use this for educational purposes** and personal password evaluation

## Weak Password Database

The analyzer includes a database of 20 commonly used weak passwords:
- 123456, 123456789, password, 12345678, qwerty, abc123, monkey, etc.

## Limitations

- Doesn't check against full breach databases (like Have I Been Pwned)
- Can't detect if password is used elsewhere
- Simple scoring model (doesn't use advanced ML)
- Doesn't check contextual weaknesses (e.g., if password uses pet names)

## Future Enhancements 🚀

- [ ] Integration with real breach databases
- [ ] Machine learning-based scoring
- [ ] Support for multiple languages
- [ ] Graphical user interface
- [ ] Password generation suggestions
- [ ] Export reports to CSV/JSON
- [ ] Multi-threading for batch processing

## Example Output

See `SAMPLE_OUTPUT.txt` for complete examples of:
- Batch testing output
- Interactive mode sessions
- Detailed reports
- Statistics summaries

## License

Free to use for educational and personal purposes.

## Author

Created for SOC (Security Operations Center) Mini Project

---

**Remember**: A strong password is your first line of defense! 🛡️
