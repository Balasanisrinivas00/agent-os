# 🔌 SAG-OS API Documentation

> **Complete API reference for SAG-OS (Security Agent Governance Operating System)**

## 📋 Table of Contents

- [Overview](#overview)
- [Authentication](#authentication)
- [Base URL](#base-url)
- [Response Formats](#response-formats)
- [Error Handling](#error-handling)
- [Rate Limiting](#rate-limiting)
- [API Endpoints](#api-endpoints)
  - [Health & Monitoring](#health--monitoring)
  - [Rule Engine](#rule-engine)
  - [Decision Making](#decision-making)
  - [Analytics & Metrics](#analytics--metrics)
  - [Audit & Logging](#audit--logging)
- [Integration Examples](#integration-examples)
- [SDKs & Libraries](#sdks--libraries)

## 🌟 Overview

The SAG-OS API provides programmatic access to all security governance features including:

- **Real-time security decisions** with sub-10ms response times
- **Comprehensive rule evaluation** with confidence scoring
- **Advanced analytics and metrics** for operational insights
- **Audit logging and compliance** tracking
- **System health monitoring** and diagnostics

## 🔐 Authentication

### Current Authentication (Development)
```http
# No authentication required for development
GET /api/health
```

### Production Authentication (Recommended)
```http
# API Key Authentication (Future)
GET /api/health
Authorization: Bearer your-api-key-here
```

## 🌐 Base URL

```
Development: http://localhost:8080
Production:  https://your-domain.com
```

## 📄 Response Formats

All API responses are in JSON format with consistent structure:

### Success Response
```json
{
  "status": "success",
  "data": { /* response data */ },
  "timestamp": "2025-10-01T10:30:00Z",
  "request_id": "req_123456789"
}
```

### Error Response
```json
{
  "status": "error",
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid request parameters",
    "details": { /* error specifics */ }
  },
  "timestamp": "2025-10-01T10:30:00Z",
  "request_id": "req_123456789"
}
```

## 🚨 Error Handling

| HTTP Code | Error Type | Description |
|-----------|------------|-------------|
| `200` | Success | Request completed successfully |
| `400` | Bad Request | Invalid request parameters |
| `401` | Unauthorized | Missing or invalid authentication |
| `403` | Forbidden | Insufficient permissions |
| `404` | Not Found | Endpoint or resource not found |
| `429` | Rate Limited | Too many requests |
| `500` | Server Error | Internal server error |
| `503` | Service Unavailable | Service temporarily unavailable |

## ⚡ Rate Limiting

| Endpoint Category | Limit | Window |
|-------------------|-------|---------|
| Health Checks | 100/min | Per IP |
| Rule Evaluations | 1000/min | Per API Key |
| Decision Requests | 500/min | Per API Key |
| Analytics | 50/min | Per API Key |

Rate limit headers:
```http
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1633024800
```

---

# 🔌 API Endpoints

## Health & Monitoring

### 🏥 Health Check
Get system health and status information.

```http
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "uptime_seconds": 3600,
  "version": "1.0.0",
  "services": {
    "rule_engine": "operational",
    "audit_logger": "operational",
    "database": "operational"
  },
  "last_check": "2025-10-01T10:30:00Z"
}
```

**Response Codes:**
- `200` - System is healthy
- `503` - System has issues

---

### 📊 System Metrics
Get comprehensive system performance metrics.

```http
GET /api/metrics
```

**Response:**
```json
{
  "performance": {
    "requests_processed": 12540,
    "average_response_time_ms": 8.5,
    "p95_response_time_ms": 15.2,
    "p99_response_time_ms": 23.1
  },
  "system": {
    "memory_usage_mb": 45,
    "cpu_utilization_percent": 8.2,
    "disk_usage_mb": 125,
    "active_connections": 15
  },
  "rules": {
    "total_rules": 25,
    "active_rules": 22,
    "disabled_rules": 3
  },
  "decisions": {
    "total_decisions": 8450,
    "allow_decisions": 7200,
    "block_decisions": 850,
    "sandbox_decisions": 400
  }
}
```

---

### 📋 System Statistics
Get detailed operational statistics.

```http
GET /api/stats
```

**Response:**
```json
{
  "operational": {
    "start_time": "2025-10-01T08:00:00Z",
    "uptime_hours": 2.5,
    "restart_count": 0
  },
  "traffic": {
    "requests_per_second": 15.2,
    "peak_requests_per_second": 45.7,
    "total_bandwidth_mb": 125.8
  },
  "errors": {
    "error_rate_percent": 0.05,
    "last_error": "2025-10-01T09:45:00Z",
    "error_count_24h": 2
  }
}
```

---

## Rule Engine

### ⚖️ Rule Evaluation
Evaluate security rules against specific requests.

```http
POST /api/evaluate
Content-Type: application/json
```

**Request Body:**
```json
{
  "request": {
    "agent_id": "web_application",
    "action": "read",
    "resource": "/sensitive/data.json",
    "context": {
      "user_id": "user123",
      "ip_address": "192.168.1.100",
      "user_agent": "Mozilla/5.0...",
      "timestamp": "2025-10-01T10:30:00Z"
    }
  },
  "options": {
    "include_explanation": true,
    "confidence_threshold": 0.8
  }
}
```

**Response:**
```json
{
  "evaluation": {
    "decision": "ALLOW",
    "reason": "User has valid permissions for resource access",
    "rule_matched": "sensitive_data_access_rule",
    "confidence": 0.95,
    "processing_time_ms": 6
  },
  "rule_details": {
    "rule_id": "rule_001",
    "rule_name": "Sensitive Data Access Control",
    "rule_category": "data_protection",
    "last_updated": "2025-09-15T12:00:00Z"
  },
  "context_analysis": {
    "risk_score": 0.15,
    "anomaly_detected": false,
    "previous_violations": 0
  }
}
```

**Response Codes:**
- `200` - Evaluation completed successfully
- `400` - Invalid request format
- `422` - Request data validation failed

---

## Decision Making

### 🎯 Rule Decision (Step 16)
**Primary endpoint for external systems to get real-time security decisions.**

```http
POST /decide
Content-Type: application/json
```

**Request Body:**
```json
{
  "agent_id": "external_system_01",
  "action": "delete",
  "resource": "critical_system_file.cfg",
  "context": {
    "user": "admin",
    "ip": "10.0.0.5",
    "session_id": "sess_789",
    "risk_factors": ["admin_action", "critical_resource"]
  }
}
```

**Response:**
```json
{
  "decision": "BLOCK",
  "reason": "Delete operation on critical resource requires additional approval",
  "confidence": 0.98,
  "rule_matched": "critical_resource_protection",
  "metadata": {
    "processing_time_ms": 4,
    "timestamp": "2025-10-01T10:30:15Z",
    "decision_id": "dec_987654321",
    "risk_assessment": "HIGH"
  },
  "recommendations": [
    "Request approval from security team",
    "Use backup procedure before deletion",
    "Document business justification"
  ]
}
```

**Decision Types:**
- `ALLOW` - Request is permitted to proceed
- `BLOCK` - Request is denied and should be stopped
- `SANDBOX` - Request requires additional monitoring/constraints

**Response Codes:**
- `200` - Decision provided successfully
- `400` - Invalid request parameters
- `422` - Missing required fields
- `500` - Decision engine error

---

### 🤖 AI Prediction
Get AI-powered security predictions and insights.

```http
POST /api/predict
Content-Type: application/json
```

**Request Body:**
```json
{
  "prediction_type": "threat_analysis",
  "data": {
    "events": [
      {
        "timestamp": "2025-10-01T10:30:00Z",
        "action": "login_attempt",
        "source_ip": "192.168.1.100",
        "user": "admin"
      }
    ],
    "context": {
      "time_window": "1h",
      "include_historical": true
    }
  }
}
```

**Response:**
```json
{
  "prediction": {
    "threat_level": "LOW",
    "confidence": 0.87,
    "risk_score": 0.23,
    "predicted_outcome": "normal_activity"
  },
  "analysis": {
    "pattern_match": "typical_admin_behavior",
    "anomalies_detected": [],
    "risk_factors": [
      "admin_privileges"
    ]
  },
  "recommendations": [
    "Continue monitoring",
    "No immediate action required"
  ]
}
```

---

## Analytics & Metrics

### 📈 Audit Statistics
Get comprehensive audit and compliance statistics.

```http
GET /api/logs/statistics
```

**Query Parameters:**
- `time_range` - Time period (`1h`, `24h`, `7d`, `30d`)
- `category` - Event category filter
- `user` - Specific user filter

```http
GET /api/logs/statistics?time_range=24h&category=security_events
```

**Response:**
```json
{
  "summary": {
    "total_events": 15420,
    "security_events": 1250,
    "compliance_events": 320,
    "error_events": 15
  },
  "breakdown": {
    "by_category": {
      "authentication": 5200,
      "authorization": 3100,
      "data_access": 4800,
      "system_changes": 2320
    },
    "by_severity": {
      "critical": 5,
      "high": 85,
      "medium": 450,
      "low": 14880
    },
    "by_decision": {
      "allow": 13200,
      "block": 1800,
      "sandbox": 420
    }
  },
  "trends": {
    "hourly_average": 642,
    "peak_hour": "14:00",
    "growth_rate": "+5.2%"
  }
}
```

---

### 🔄 Replay Testing
Replay historical events for testing and validation.

```http
GET /api/replay
```

**Query Parameters:**
- `event_id` - Specific event to replay
- `time_range` - Time period for batch replay
- `dry_run` - Test mode without actual execution

```http
GET /api/replay?time_range=1h&dry_run=true
```

**Response:**
```json
{
  "replay_session": {
    "session_id": "replay_123456",
    "events_replayed": 145,
    "start_time": "2025-10-01T10:30:00Z",
    "duration_ms": 2350
  },
  "results": {
    "successful": 142,
    "failed": 3,
    "skipped": 0
  },
  "changes_detected": [
    {
      "event_id": "evt_789",
      "original_decision": "ALLOW",
      "replay_decision": "SANDBOX",
      "reason": "Updated security policy"
    }
  ]
}
```

---

### 🏛️ Version Control
Access system versioning and change history.

```http
GET /api/version-control
```

**Response:**
```json
{
  "current_version": {
    "version": "1.0.0",
    "build": "20251001.1030",
    "release_date": "2025-10-01T08:00:00Z",
    "git_commit": "a1b2c3d4e5f6"
  },
  "recent_changes": [
    {
      "version": "1.0.0",
      "date": "2025-10-01T08:00:00Z",
      "changes": [
        "Added Step 16 Rule Decision API",
        "Enhanced performance monitoring",
        "Fixed audit logging edge cases"
      ]
    }
  ],
  "system_config": {
    "config_version": "1.2.3",
    "last_updated": "2025-10-01T07:45:00Z",
    "pending_updates": false
  }
}
```

---

### 🎮 Rule Engine Status
Get detailed rule engine operational status.

```http
GET /rule-engine/status
```

**Response:**
```json
{
  "engine_status": {
    "status": "operational",
    "uptime_seconds": 7200,
    "rules_loaded": 25,
    "last_reload": "2025-10-01T08:15:00Z"
  },
  "performance": {
    "decisions_per_second": 125.5,
    "average_decision_time_ms": 4.2,
    "cache_hit_rate": 0.78
  },
  "rule_categories": {
    "authentication": 8,
    "authorization": 12,
    "data_protection": 5
  },
  "recent_decisions": [
    {
      "timestamp": "2025-10-01T10:29:55Z",
      "decision": "ALLOW",
      "rule": "user_data_access",
      "processing_time_ms": 3
    }
  ]
}
```

---

# 🛠️ Integration Examples

## JavaScript/Node.js

```javascript
const axios = require('axios');

class SAGOSClient {
    constructor(baseURL = 'http://localhost:8080') {
        this.client = axios.create({
            baseURL,
            timeout: 5000,
            headers: {
                'Content-Type': 'application/json'
            }
        });
    }

    async checkHealth() {
        const response = await this.client.get('/api/health');
        return response.data;
    }

    async makeDecision(agentId, action, resource, context = {}) {
        const response = await this.client.post('/decide', {
            agent_id: agentId,
            action,
            resource,
            context
        });
        return response.data;
    }

    async getMetrics() {
        const response = await this.client.get('/api/metrics');
        return response.data;
    }
}

// Usage example
const sagos = new SAGOSClient();

async function example() {
    // Check system health
    const health = await sagos.checkHealth();
    console.log('System status:', health.status);

    // Make a security decision
    const decision = await sagos.makeDecision(
        'web_app',
        'read',
        'user_profile.json',
        { user: 'john_doe', ip: '192.168.1.100' }
    );
    
    console.log('Decision:', decision.decision);
    console.log('Confidence:', decision.confidence);
}
```

## Python

```python
import requests
import json
from typing import Dict, Any

class SAGOSClient:
    def __init__(self, base_url: str = "http://localhost:8080"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json'
        })

    def check_health(self) -> Dict[str, Any]:
        """Check system health status"""
        response = self.session.get(f"{self.base_url}/api/health")
        response.raise_for_status()
        return response.json()

    def make_decision(self, agent_id: str, action: str, resource: str, 
                     context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Request a security decision"""
        payload = {
            "agent_id": agent_id,
            "action": action,
            "resource": resource,
            "context": context or {}
        }
        
        response = self.session.post(f"{self.base_url}/decide", 
                                   json=payload)
        response.raise_for_status()
        return response.json()

    def get_metrics(self) -> Dict[str, Any]:
        """Get system metrics"""
        response = self.session.get(f"{self.base_url}/api/metrics")
        response.raise_for_status()
        return response.json()

# Usage example
if __name__ == "__main__":
    client = SAGOSClient()
    
    # Check health
    health = client.check_health()
    print(f"System status: {health['status']}")
    
    # Make decision
    decision = client.make_decision(
        agent_id="python_app",
        action="write",
        resource="config.yaml",
        context={"user": "admin", "source": "api"}
    )
    
    print(f"Decision: {decision['decision']}")
    print(f"Reason: {decision['reason']}")
    print(f"Confidence: {decision['confidence']}")
```

## cURL Examples

```bash
# Health check
curl -X GET http://localhost:8080/api/health

# Make a decision
curl -X POST http://localhost:8080/decide \
  -H "Content-Type: application/json" \
  -d '{
    "agent_id": "cli_tool",
    "action": "delete",
    "resource": "important_file.txt",
    "context": {
      "user": "operator",
      "justification": "cleanup_procedure"
    }
  }'

# Get system metrics
curl -X GET http://localhost:8080/api/metrics

# Get audit statistics
curl -X GET "http://localhost:8080/api/logs/statistics?time_range=24h"
```

## Postman Collection

Import this collection for easy API testing:

```json
{
  "info": {
    "name": "SAG-OS API Collection",
    "description": "Complete API collection for SAG-OS testing",
    "version": "1.0.0"
  },
  "item": [
    {
      "name": "Health Check",
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "{{base_url}}/api/health",
          "host": ["{{base_url}}"],
          "path": ["api", "health"]
        }
      }
    },
    {
      "name": "Rule Decision",
      "request": {
        "method": "POST",
        "header": [
          {
            "key": "Content-Type",
            "value": "application/json"
          }
        ],
        "body": {
          "mode": "raw",
          "raw": "{\n  \"agent_id\": \"test_agent\",\n  \"action\": \"read\",\n  \"resource\": \"test_file.txt\",\n  \"context\": {\n    \"user\": \"test_user\"\n  }\n}"
        },
        "url": {
          "raw": "{{base_url}}/decide",
          "host": ["{{base_url}}"],
          "path": ["decide"]
        }
      }
    }
  ],
  "variable": [
    {
      "key": "base_url",
      "value": "http://localhost:8080"
    }
  ]
}
```

---

# 📚 SDKs & Libraries

## Official SDKs (Coming Soon)

- **Python SDK**: `pip install sagos-sdk`
- **Node.js SDK**: `npm install @sagos/sdk`
- **Java SDK**: `maven: com.sagos:sagos-sdk`
- **Go SDK**: `go get github.com/sagos/go-sdk`

## Community Libraries

- **PHP Client**: [sagos-php-client](https://github.com/community/sagos-php)
- **Ruby Gem**: [sagos-ruby](https://github.com/community/sagos-ruby)
- **C# SDK**: [SAG-OS.NET](https://github.com/community/sagos-dotnet)

---

# 🔧 Advanced Configuration

## Webhook Integration

Configure webhooks for real-time notifications:

```json
{
  "webhooks": {
    "decision_made": "https://your-app.com/webhooks/decision",
    "rule_violated": "https://your-app.com/webhooks/violation",
    "system_alert": "https://your-app.com/webhooks/alert"
  }
}
```

## Custom Headers

Add custom headers for enhanced integration:

```http
X-SAG-OS-Client: your-application-name
X-SAG-OS-Version: 1.0.0
X-Request-ID: unique-request-identifier
X-Trace-ID: distributed-trace-id
```

---

**📞 Support & Feedback**

- 📧 **Email**: [support@sagos.dev](mailto:support@sagos.dev)
- 💬 **Discord**: [Join our community](https://discord.gg/sagos)
- 🐛 **Issues**: [GitHub Issues](https://github.com/Balasanisrinivas00/agenth-os/issues)
- 📖 **Documentation**: [Full Docs](https://docs.sagos.dev)

---

*Last updated: October 1, 2025 | Version 1.0.0*