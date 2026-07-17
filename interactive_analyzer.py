"""
Interactive Password Strength Analyzer
Allows users to test their passwords interactively.
"""

import sys
from password_strength_analyzer import PasswordStrengthAnalyzer, print_report


def get_color(strength):
    """Get ANSI color code based on strength."""
    colors = {
        'Very Strong': '\033[92m',    # Green
        'Strong': '\033[94m',          # Blue
        'Moderate': '\033[93m',        # Yellow
        'Weak': '\033[91m',            # Red
        'Very Weak': '\033[91m'        # Red
    }
    return colors.get(strength, '\033[0m')


def reset_color():
    """Reset ANSI color code."""
    return '\033[0m'


def interactive_analyzer():
    """Run interactive password analyzer."""
    analyzer = PasswordStrengthAnalyzer()
    
    print("\n" + "="*60)
    print("🔐 INTERACTIVE PASSWORD STRENGTH ANALYZER 🔐".center(60))
    print("="*60)
    print("\nInstructions:")
    print("  - Enter a password to analyze its strength")
    print("  - Type 'quit' or 'exit' to end the program")
    print("  - Type 'help' for tips on strong passwords")
    print("="*60 + "\n")
    
    test_count = 0
    
    while True:
        try:
            user_input = input("Enter password to analyze (or 'quit'/'help'): ").strip()
            
            if not user_input:
                print("⚠️  Please enter a password.\n")
                continue
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n✓ Thank you for using Password Strength Analyzer!")
                print(f"📊 Total passwords analyzed: {test_count}\n")
                break
            
            if user_input.lower() == 'help':
                print("\n" + "-"*60)
                print("💡 TIPS FOR STRONG PASSWORDS:")
                print("-"*60)
                print("✓ Minimum 12 characters (8 minimum)")
                print("✓ Mix uppercase and lowercase letters")
                print("✓ Include numbers (0-9)")
                print("✓ Include special characters (!@#$%^&*)")
                print("✓ Avoid common words or patterns")
                print("✓ Avoid sequential characters (abc, 123)")
                print("✓ Avoid repeating characters (aaa, 111)")
                print("✓ Make it unique and memorable")
                print("-"*60 + "\n")
                continue
            
            test_count += 1
            report = analyzer.analyze(user_input)
            
            # Print custom formatted report
            strength = report['strength']
            color = get_color(strength)
            
            print(f"\n{color}{'='*60}")
            print(f"ANALYSIS RESULT - {strength}".center(60))
            print(f"{'='*60}{reset_color()}")
            print(f"Length:       {report['length']} characters")
            print(f"Score:        {report['score']}/100")
            print(f"Strength:     {color}{strength}{reset_color()}")
            print("-"*60)
            print("Feedback:")
            for item in report['feedback']:
                print(f"  {item}")
            print(f"{'='*60}\n")
            
        except KeyboardInterrupt:
            print("\n\n✓ Program interrupted. Thank you for using Password Strength Analyzer!")
            break
        except Exception as e:
            print(f"❌ Error: {e}\n")


def batch_test():
    """Run batch test mode (for testing multiple passwords at once)."""
    analyzer = PasswordStrengthAnalyzer()
    
    test_passwords = [
        'pass123',
        'MyPassword123',
        'Secure@Pass2024!',
        'qwerty123',
        'Test123!@#Secure'
    ]
    
    print("\n" + "="*60)
    print("BATCH TEST MODE - Testing 5 sample passwords")
    print("="*60 + "\n")
    
    for pwd in test_passwords:
        report = analyzer.analyze(pwd)
        print(f"Testing: {'*' * len(pwd)} (length: {len(pwd)})")
        print(f"  Strength: {report['strength']} (Score: {report['score']}/100)")
        print()


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--batch':
        batch_test()
    else:
        interactive_analyzer()
