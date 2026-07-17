"""
Password Strength Analyzer
Analyzes and evaluates the strength of passwords based on multiple criteria.
"""

import re
import json
from datetime import datetime


class PasswordStrengthAnalyzer:
    """Analyzes password strength based on multiple criteria."""
    
    def __init__(self):
        """Initialize the analyzer with strength criteria."""
        self.criteria = {
            'length': {'min': 8, 'weight': 20},
            'uppercase': {'weight': 15},
            'lowercase': {'weight': 15},
            'digits': {'weight': 20},
            'special': {'weight': 20},
            'no_common': {'weight': 10}
        }
        
        # Common weak passwords
        self.common_passwords = {
            '123456', '123456789', 'password', '12345678', 'qwerty',
            'abc123', 'monkey', '1234567', 'letmein', 'trustno1',
            'dragon', 'baseball', '111111', 'iloveyou', 'master',
            'sunshine', 'ashley', 'bailey', 'passw0rd', 'shadow'
        }
    
    def analyze(self, password):
        """
        Analyze password strength and return detailed report.
        
        Args:
            password (str): Password to analyze
            
        Returns:
            dict: Analysis report with score and recommendations
        """
        if not password:
            return self._create_report(password, 0, 'Very Weak')
        
        score = 0
        feedback = []
        
        # Check length
        length_score = self._check_length(password)
        score += length_score
        if len(password) < 8:
            feedback.append("❌ Password is too short (minimum 8 characters)")
        elif len(password) < 12:
            feedback.append("⚠️  Consider using at least 12 characters")
        else:
            feedback.append(f"✓ Good length ({len(password)} characters)")
        
        # Check uppercase
        if re.search(r'[A-Z]', password):
            score += self.criteria['uppercase']['weight']
            feedback.append("✓ Contains uppercase letters")
        else:
            feedback.append("❌ Add uppercase letters (A-Z)")
        
        # Check lowercase
        if re.search(r'[a-z]', password):
            score += self.criteria['lowercase']['weight']
            feedback.append("✓ Contains lowercase letters")
        else:
            feedback.append("❌ Add lowercase letters (a-z)")
        
        # Check digits
        if re.search(r'\d', password):
            score += self.criteria['digits']['weight']
            feedback.append("✓ Contains numbers")
        else:
            feedback.append("❌ Add numbers (0-9)")
        
        # Check special characters
        if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>?/\\|`~]', password):
            score += self.criteria['special']['weight']
            feedback.append("✓ Contains special characters")
        else:
            feedback.append("❌ Add special characters (!@#$%^&*)")
        
        # Check for common patterns
        if not self._is_common(password):
            score += self.criteria['no_common']['weight']
            feedback.append("✓ Not a common password")
        else:
            feedback.append("❌ This is a commonly used password")
        
        # Check for sequential patterns
        if self._has_sequential_chars(password):
            score -= 10
            feedback.append("⚠️  Avoid sequential characters (abc, 123)")
        
        # Check for repeated characters
        if self._has_repeated_chars(password):
            score -= 5
            feedback.append("⚠️  Avoid repeated characters (aaa, 111)")
        
        # Normalize score
        score = max(0, min(100, score))
        
        # Determine strength level
        strength = self._get_strength_level(score)
        
        return self._create_report(password, score, strength, feedback)
    
    def _check_length(self, password):
        """Check password length and return points."""
        length = len(password)
        if length < 8:
            return 0
        elif length < 12:
            return 10
        elif length < 16:
            return 15
        else:
            return 20
    
    def _is_common(self, password):
        """Check if password is in common passwords list."""
        return password.lower() in self.common_passwords
    
    def _has_sequential_chars(self, password):
        """Check for sequential character patterns."""
        patterns = [
            'abc', 'bcd', 'cde', 'def', 'efg', 'fgh', 'ghi', 'hij', 'ijk', 'jkl',
            'klm', 'lmn', 'mno', 'nop', 'opq', 'pqr', 'qrs', 'rst', 'stu', 'tuv',
            'uvw', 'vwx', 'wxy', 'xyz', '123', '234', '345', '456', '567', '678',
            '789', '890', '012'
        ]
        for pattern in patterns:
            if pattern in password.lower():
                return True
        return False
    
    def _has_repeated_chars(self, password):
        """Check for repeated character patterns."""
        return bool(re.search(r'(.)\1{2,}', password))
    
    def _get_strength_level(self, score):
        """Determine strength level based on score."""
        if score >= 80:
            return 'Very Strong'
        elif score >= 60:
            return 'Strong'
        elif score >= 40:
            return 'Moderate'
        elif score >= 20:
            return 'Weak'
        else:
            return 'Very Weak'
    
    def _create_report(self, password, score, strength, feedback=None):
        """Create a detailed analysis report."""
        return {
            'password': '*' * len(password),  # Hide actual password
            'length': len(password),
            'score': score,
            'strength': strength,
            'feedback': feedback or [],
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }


def print_report(report):
    """Print a formatted password analysis report."""
    print("\n" + "="*60)
    print("PASSWORD STRENGTH ANALYSIS REPORT")
    print("="*60)
    print(f"Password:     {report['password']}")
    print(f"Length:       {report['length']} characters")
    print(f"Score:        {report['score']}/100")
    print(f"Strength:     {report['strength']}")
    print(f"Timestamp:    {report['timestamp']}")
    print("-"*60)
    print("Feedback:")
    if report['feedback']:
        for item in report['feedback']:
            print(f"  {item}")
    else:
        print("  No specific feedback available")
    print("="*60 + "\n")


def main():
    """Main function to demonstrate password strength analyzer."""
    analyzer = PasswordStrengthAnalyzer()
    
    # Test passwords
    test_passwords = [
        '123456',
        'password',
        'MyPassword123',
        'P@ssw0rd!',
        'SecureP@ssw0rd2024!',
        'aaaaaa',
        'abc123def',
        'MyDog2024!@#'
    ]
    
    print("\n" + "🔐 " + "PASSWORD STRENGTH ANALYZER".center(58) + " 🔐")
    
    results = []
    
    for pwd in test_passwords:
        report = analyzer.analyze(pwd)
        results.append(report)
        print_report(report)
    
    # Summary statistics
    print("\n" + "="*60)
    print("SUMMARY STATISTICS")
    print("="*60)
    
    strength_counts = {}
    for report in results:
        strength = report['strength']
        strength_counts[strength] = strength_counts.get(strength, 0) + 1
    
    for strength in ['Very Strong', 'Strong', 'Moderate', 'Weak', 'Very Weak']:
        count = strength_counts.get(strength, 0)
        percentage = (count / len(results)) * 100
        print(f"{strength:15} : {count:2} ({percentage:5.1f}%)")
    
    avg_score = sum(r['score'] for r in results) / len(results)
    print(f"\nAverage Score: {avg_score:.1f}/100")
    print("="*60 + "\n")


if __name__ == '__main__':
    main()
