# 🤝 Contributing to SAG-OS

> **Welcome to the SAG-OS community! We're excited to have you contribute to the future of security governance.**

## 🌟 Overview

SAG-OS (Security Agent Governance Operating System) is an open-source project that thrives on community contributions. Whether you're fixing bugs, adding features, improving documentation, or suggesting enhancements, your contributions are valuable and appreciated.

## 📋 Table of Contents

- [Getting Started](#getting-started)
- [Development Environment](#development-environment)
- [Coding Standards](#coding-standards)
- [Branch Strategy](#branch-strategy)
- [Pull Request Process](#pull-request-process)
- [Testing Requirements](#testing-requirements)
- [Documentation Guidelines](#documentation-guidelines)
- [Issue Reporting](#issue-reporting)
- [Community Guidelines](#community-guidelines)

## 🚀 Getting Started

### Prerequisites

Before contributing, ensure you have:

- **Python 3.8+** (Recommended: 3.9+)
- **Git** for version control
- **GitHub account** for pull requests
- **Basic understanding** of web APIs and security concepts

### Quick Setup

1. **Fork the repository**
   ```bash
   # Click "Fork" on GitHub, then clone your fork
   git clone https://github.com/YOUR_USERNAME/agenth-os.git
   cd agenth-os
   ```

2. **Set up development environment**
   ```bash
   # Create virtual environment
   python -m venv .venv
   
   # Activate virtual environment
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Verify setup**
   ```bash
   # Run the server
   python working_gcp_server.py
   
   # Run tests
   python integration_test_suite.py
   ```

## 🛠️ Development Environment

### Project Structure

```
agenth-os/
├── 📄 working_gcp_server.py        # Main server application
├── 🎨 gcp_style_dashboard.html     # Web interface
├── 🧪 integration_test_suite.py    # Test framework
├── 📊 sag_os_audit.db              # SQLite database
├── 📁 sag_os_demo/                 # Demo components
├── 📝 *.md                         # Documentation files
├── 🐍 .venv/                       # Virtual environment
├── 📄 requirements.txt             # Python dependencies
└── 🔧 .gitignore                   # Git ignore rules
```

### Development Tools

**Recommended IDE/Editors:**
- **VS Code** with Python extension
- **PyCharm** Professional or Community
- **Sublime Text** with Python packages
- **Vim/Neovim** with Python plugins

**Essential Extensions (VS Code):**
- Python (Microsoft)
- Python Docstring Generator
- GitLens
- REST Client (for API testing)

### Environment Variables

```bash
# Development configuration
export SAG_OS_DEBUG=true             # Enable debug logging
export SAG_OS_PORT=8080              # Server port
export SAG_OS_DB_PATH=sag_os_audit.db # Database path
export SAG_OS_LOG_LEVEL=DEBUG        # Logging level
```

## 📝 Coding Standards

### Python Style Guide

We follow **PEP 8** with some project-specific conventions:

#### Code Formatting

```python
# ✅ Good - Use descriptive function names
def handle_rule_decision(self, request_data: dict) -> dict:
    """
    Process rule decision request and return security verdict.
    
    Args:
        request_data: Dictionary containing agent_id, action, resource, context
        
    Returns:
        dict: Decision response with verdict, reason, and confidence
        
    Raises:
        ValueError: If required fields are missing
    """
    pass

# ❌ Bad - Unclear function name
def process(data):
    pass
```

#### Variable Naming

```python
# ✅ Good - Descriptive names
agent_id = request_data.get('agent_id')
decision_confidence = 0.95
rule_engine_status = 'operational'

# ❌ Bad - Unclear abbreviations
aid = data.get('aid')
conf = 0.95
status = 'ok'
```

#### Class Structure

```python
class SAGOSHandler(BaseHTTPRequestHandler):
    """SAG-OS HTTP request handler with security decision capabilities."""
    
    def __init__(self, *args, **kwargs):
        """Initialize handler with rule engine and audit logger."""
        self.rule_engine = RuleEngine()
        self.audit_logger = AuditLogger()
        super().__init__(*args, **kwargs)
    
    def handle_decision_request(self) -> None:
        """Handle POST /decide endpoint for security decisions."""
        # Implementation here
        pass
```

#### Error Handling

```python
# ✅ Good - Specific error handling
try:
    decision = self.rule_engine.evaluate(request)
    return self.format_decision_response(decision)
except ValidationError as e:
    self.send_json_response({'error': f'Invalid request: {e}'}, 400)
except RuleEngineError as e:
    self.send_json_response({'error': f'Rule evaluation failed: {e}'}, 500)
except Exception as e:
    logger.error(f"Unexpected error in decision handling: {e}")
    self.send_json_response({'error': 'Internal server error'}, 500)

# ❌ Bad - Generic error handling
try:
    # Some operation
    pass
except:
    return {'error': 'Something went wrong'}
```

### HTML/CSS Standards

```html
<!-- ✅ Good - Semantic HTML with proper structure -->
<div class="dashboard-section" id="rule-engine-status">
    <h2 class="section-title">Rule Engine Status</h2>
    <div class="status-indicator status-operational">
        <span class="status-text">Operational</span>
    </div>
</div>

<!-- ❌ Bad - Non-semantic markup -->
<div class="box">
    <div class="text">Status: OK</div>
</div>
```

### JSON API Standards

```json
// ✅ Good - Consistent API response format
{
  "decision": "ALLOW",
  "reason": "User has valid permissions",
  "confidence": 0.95,
  "metadata": {
    "processing_time_ms": 5,
    "timestamp": "2025-10-01T10:30:00Z",
    "rule_matched": "user_access_rule"
  }
}

// ❌ Bad - Inconsistent format
{
  "result": "ok",
  "msg": "allowed",
  "time": 5
}
```

## 🌿 Branch Strategy

We use **Git Flow** with the following branch types:

### Branch Types

| Branch Type | Purpose | Naming Convention | Example |
|-------------|---------|-------------------|---------|
| `main` | Production-ready code | `main` | `main` |
| `develop` | Integration branch | `develop` | `develop` |
| `feature` | New features | `feature/description` | `feature/api-authentication` |
| `bugfix` | Bug fixes | `bugfix/issue-description` | `bugfix/rule-engine-timeout` |
| `hotfix` | Critical production fixes | `hotfix/description` | `hotfix/security-vulnerability` |
| `release` | Release preparation | `release/version` | `release/1.1.0` |

### Workflow

1. **Create feature branch from develop**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes and commit**
   ```bash
   git add .
   git commit -m "feat: add new rule decision API endpoint"
   ```

3. **Push and create pull request**
   ```bash
   git push origin feature/your-feature-name
   # Create PR on GitHub targeting 'develop'
   ```

### Commit Message Format

We use **Conventional Commits** format:

```bash
# Format: <type>(<scope>): <description>

# Types:
feat: new feature
fix: bug fix
docs: documentation changes
style: formatting changes
refactor: code refactoring
test: test-related changes
chore: maintenance tasks

# Examples:
feat(api): add authentication middleware
fix(dashboard): resolve responsive layout issues  
docs(readme): update installation instructions
test(integration): add edge case validation
```

## 🔄 Pull Request Process

### Before Creating a PR

1. **Ensure your branch is up to date**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout your-feature-branch
   git rebase develop
   ```

2. **Run all tests**
   ```bash
   python integration_test_suite.py
   ```

3. **Check code style**
   ```bash
   # Install flake8 if not available
   pip install flake8
   flake8 working_gcp_server.py
   ```

### PR Template

When creating a pull request, use this template:

```markdown
## 📝 Description
Brief description of changes and motivation.

## 🔄 Type of Change
- [ ] Bug fix (non-breaking change)
- [ ] New feature (non-breaking change)
- [ ] Breaking change (fix or feature causing existing functionality to not work)
- [ ] Documentation update

## 🧪 Testing
- [ ] All existing tests pass
- [ ] New tests added for new functionality
- [ ] Manual testing completed

## 📋 Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No new warnings or errors

## 🔗 Related Issues
Closes #123
Related to #456

## 📸 Screenshots (if applicable)
[Include before/after screenshots for UI changes]
```

### Review Process

1. **Automated Checks**: All PRs must pass automated tests
2. **Code Review**: At least one maintainer review required
3. **Testing**: Manual testing for significant changes
4. **Documentation**: Updates must include relevant documentation
5. **Approval**: Maintainer approval required before merge

## 🧪 Testing Requirements

### Test Categories

1. **Unit Tests**: Test individual functions and classes
2. **Integration Tests**: Test component interactions
3. **API Tests**: Test all endpoints with various inputs
4. **Performance Tests**: Ensure response time requirements
5. **Security Tests**: Validate security controls

### Writing Tests

```python
# Example test structure
import unittest
from unittest.mock import Mock, patch
from working_gcp_server import SAGOSGCPHandler

class TestRuleDecisionAPI(unittest.TestCase):
    """Test suite for Rule Decision API (Step 16)."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.handler = SAGOSGCPHandler()
        self.valid_request = {
            'agent_id': 'test_agent',
            'action': 'read',
            'resource': 'test_file.txt'
        }
    
    def test_valid_decision_request(self):
        """Test valid decision request returns proper response."""
        # Test implementation
        pass
        
    def test_missing_required_fields(self):
        """Test request validation for missing required fields."""
        # Test implementation
        pass
    
    def test_performance_requirement(self):
        """Test response time is under 10ms requirement."""
        # Performance test implementation
        pass

if __name__ == '__main__':
    unittest.main()
```

### Running Tests

```bash
# Run all tests
python integration_test_suite.py

# Run specific test file
python -m unittest test_rule_engine.py

# Run with coverage
pip install coverage
coverage run integration_test_suite.py
coverage report
```

## 📚 Documentation Guidelines

### Documentation Types

1. **Code Comments**: Inline explanations for complex logic
2. **Docstrings**: Function and class documentation
3. **API Documentation**: Endpoint specifications
4. **User Guides**: Setup and usage instructions
5. **Developer Guides**: Architecture and contribution info

### Documentation Standards

```python
def handle_rule_decision(self, request_data: dict) -> dict:
    """
    Process security decision request using rule engine.
    
    This method evaluates incoming requests against configured security
    rules and returns a decision (ALLOW/BLOCK/SANDBOX) with confidence
    scoring and audit logging.
    
    Args:
        request_data (dict): Request containing:
            - agent_id (str): Identifier for requesting agent
            - action (str): Action being requested (read/write/delete)
            - resource (str): Resource being accessed
            - context (dict, optional): Additional context information
    
    Returns:
        dict: Decision response containing:
            - decision (str): Security verdict (ALLOW/BLOCK/SANDBOX)
            - reason (str): Human-readable explanation
            - confidence (float): Decision confidence (0.0-1.0)
            - metadata (dict): Additional decision information
    
    Raises:
        ValueError: If required fields are missing from request
        RuleEngineError: If rule evaluation fails
    
    Example:
        >>> request = {
        ...     'agent_id': 'web_app',
        ...     'action': 'read',
        ...     'resource': 'user_data.json'
        ... }
        >>> response = handler.handle_rule_decision(request)
        >>> print(response['decision'])
        'ALLOW'
    """
    pass
```

### Markdown Standards

```markdown
# Use clear hierarchical structure
## Primary sections use H2
### Subsections use H3

# Include code examples with language specification
```python
def example_function():
    return "Hello, World!"
```

# Use tables for structured information
| Feature | Status | Notes |
|---------|--------|-------|
| API Auth | ✅ Complete | OAuth2 support |
| Rate Limiting | 🔄 In Progress | Redis backend |

# Include helpful badges and indicators
[![Build Status](https://img.shields.io/badge/build-passing-green.svg)]()
```

## 🐛 Issue Reporting

### Bug Reports

Use this template for bug reports:

```markdown
## 🐛 Bug Report

**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Start SAG-OS server
2. Send POST request to /decide
3. Include specific payload
4. See error

**Expected behavior**
Clear description of expected outcome.

**Actual behavior**
What actually happened.

**Environment:**
- OS: [e.g., Windows 10, macOS Big Sur, Ubuntu 20.04]
- Python Version: [e.g., 3.9.7]
- SAG-OS Version: [e.g., 1.0.0]

**Additional context**
- Error logs
- Screenshots
- Related issues
```

### Feature Requests

```markdown
## 💡 Feature Request

**Is your feature request related to a problem?**
Clear description of the problem.

**Describe the solution you'd like**
Clear description of desired functionality.

**Describe alternatives you've considered**
Alternative solutions or features considered.

**Additional context**
- Use cases
- Implementation ideas
- Related features
```

## 👥 Community Guidelines

### Code of Conduct

1. **Be Respectful**: Treat all community members with respect
2. **Be Inclusive**: Welcome people of all backgrounds and identities
3. **Be Collaborative**: Work together constructively
4. **Be Patient**: Help newcomers learn and grow
5. **Be Professional**: Maintain professional communication

### Communication Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: General questions and community chat
- **Discord**: Real-time community support (coming soon)
- **Email**: Security issues and private matters

### Getting Help

1. **Check Documentation**: README.md and API_DOCUMENTATION.md
2. **Search Issues**: Look for existing solutions
3. **Ask Questions**: Create a GitHub Discussion
4. **Join Community**: Connect with other contributors

## 🏆 Recognition

### Contributor Levels

- **First-time Contributor**: Welcome! Your first PR is special
- **Regular Contributor**: 5+ merged PRs
- **Core Contributor**: 20+ PRs and ongoing involvement
- **Maintainer**: Trusted with project direction and reviews

### Recognition Programs

- **Contributor Hall of Fame**: Featured in README.md
- **Monthly Recognition**: Highlighted in project updates
- **Conference Speaking**: Opportunities to present SAG-OS
- **Early Access**: Preview upcoming features

## 📈 Development Roadmap

### Current Priorities

1. **Performance Optimization**: Sub-5ms response times
2. **Authentication System**: OAuth2 and API key support
3. **Enhanced Analytics**: Machine learning insights
4. **Mobile Dashboard**: iOS and Android interfaces
5. **Cloud Integration**: AWS, Azure, GCP connectors

### How to Contribute to Roadmap

1. Review [GitHub Projects](https://github.com/Balasanisrinivas00/agenth-os/projects)
2. Comment on roadmap issues
3. Propose new features via GitHub Discussions
4. Submit PRs for priority items

## 🔒 Security

### Reporting Security Issues

**Do NOT create public issues for security vulnerabilities.**

Instead:
1. Email: [security@sagos.dev](mailto:security@sagos.dev)
2. Include detailed description
3. Provide reproduction steps
4. Allow 90 days for resolution

### Security Best Practices

- Never commit secrets or credentials
- Use environment variables for configuration
- Follow secure coding practices
- Validate all inputs thoroughly
- Implement proper error handling

## 📜 License

By contributing to SAG-OS, you agree that your contributions will be licensed under the MIT License.

---

## 🙏 Thank You!

Thank you for contributing to SAG-OS! Your efforts help make security governance more accessible and effective for everyone.

**Questions?** Don't hesitate to reach out:
- 💬 [GitHub Discussions](https://github.com/Balasanisrinivas00/agenth-os/discussions)
- 📧 [Email the maintainers](mailto:maintainers@sagos.dev)
- 🐛 [Report issues](https://github.com/Balasanisrinivas00/agenth-os/issues)

---

*Happy coding! 🚀*