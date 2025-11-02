# Testing Guide - NPA AI Chatbot

Comprehensive testing scenarios for the MVP.

## Manual Testing Checklist

### 1. Backend API Testing

#### Health Check
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "components": {
    "api": "operational",
    "vector_db": "operational",
    "llm": "operational"
  }
}
```

#### Chat Endpoint
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is NPA?",
    "session_id": null
  }'
```

Expected: AI response with session_id

### 2. Chat Functionality Testing

#### Test Case 1: General Information
**Input:** "What is the Nigerian Ports Authority?"

**Expected:**
- Response mentions NPA's role
- Information about port operations
- Sources cited from knowledge base

#### Test Case 2: Port Services
**Input:** "What services does NPA provide?"

**Expected:**
- List of services (cargo handling, permits, etc.)
- Relevant information from knowledge base

#### Test Case 3: Contact Information
**Input:** "How can I contact NPA?"

**Expected:**
- Contact details (phone, email, address)
- Office locations

### 3. Permit Application Workflow

#### Test Case 4: Permit Application - Full Flow

**Step 1:** Start application
```
User: "I want to apply for a port permit"
```

**Expected:**
- Bot acknowledges request
- Asks for first piece of information (applicant name)

**Step 2:** Provide information
```
User: "My name is John Doe"
Bot: "Thank you, John. What is your company name?"

User: "ABC Shipping Ltd"
Bot: "Great! What is your email address?"

User: "john@abcshipping.com"
Bot: "What is your phone number?"

User: "+234-800-123-4567"
Bot: "What type of cargo will you be handling?"

User: "Containerized goods"
Bot: "What is the vessel name?"

User: "MV Ocean Star"
Bot: "When is the expected arrival date?"

User: "2024-12-15"
Bot: "Which port location?"

User: "Lagos Port Complex"
Bot: "Any additional information?"

User: "Urgent shipment"
```

**Expected Final Response:**
- Confirmation message
- Application ID (format: NPA-YYYYMMDD-XXXXXXXX)
- Next steps information

#### Test Case 5: Verify ERP Submission

After completing application:

```bash
curl http://localhost:5001/api/permit/list
```

**Expected:**
- Application appears in list
- All submitted data is present
- Status is "pending_review"

### 4. Error Handling

#### Test Case 6: Invalid Input
**Input:** Empty message

**Expected:**
- Validation error
- Helpful error message

#### Test Case 7: Backend Offline
**Action:** Stop backend, try to send message

**Expected:**
- Frontend shows error message
- Suggests trying again later

### 5. Session Management

#### Test Case 8: Multiple Sessions
**Action:** Open two browser tabs

**Expected:**
- Each tab maintains separate session
- Messages don't mix between tabs

#### Test Case 9: Session Persistence
**Action:** Send messages, refresh page

**Expected:**
- Session ID maintained (if implemented)
- Or new session starts cleanly

### 6. UI/UX Testing

#### Test Case 10: Chat Widget Behavior
- [ ] Widget button visible on page load
- [ ] Clicking opens chat window
- [ ] Close button works
- [ ] Messages scroll automatically
- [ ] Input field accepts text
- [ ] Send button enabled/disabled appropriately
- [ ] Loading indicator shows during API call

#### Test Case 11: Responsive Design
Test on different screen sizes:
- [ ] Desktop (1920x1080)
- [ ] Laptop (1366x768)
- [ ] Tablet (768x1024)
- [ ] Mobile (375x667)

### 7. Performance Testing

#### Test Case 12: Response Time
**Action:** Send 10 messages, measure response time

**Expected:**
- Average response time < 3 seconds
- No timeouts

#### Test Case 13: Concurrent Users
**Action:** Open 5 browser tabs, send messages simultaneously

**Expected:**
- All requests handled successfully
- No crashes or errors

### 8. WhatsApp Integration Testing (Optional)

#### Test Case 14: WhatsApp Message
**Action:** Send message to Twilio WhatsApp number

**Expected:**
- Receive automated response
- Response is contextually relevant

#### Test Case 15: WhatsApp Workflow
**Action:** Complete permit application via WhatsApp

**Expected:**
- Bot guides through all steps
- Application submitted to ERP
- Confirmation sent via WhatsApp

## Automated Testing

### Unit Tests (Future Implementation)

Create `backend/tests/test_chat.py`:

```python
import pytest
from app.chat import detect_workflow

def test_detect_workflow_permit():
    assert detect_workflow("I want to apply for a permit") == "permit_application"
    assert detect_workflow("need a port permit") == "permit_application"
    
def test_detect_workflow_none():
    assert detect_workflow("Hello") is None
```

Run tests:
```bash
cd backend
pytest tests/
```

### Integration Tests

Create `backend/tests/test_api.py`:

```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_chat_endpoint():
    response = client.post("/api/chat", json={
        "message": "Hello",
        "session_id": None
    })
    assert response.status_code == 200
    assert "message" in response.json()
    assert "session_id" in response.json()
```

## Load Testing

### Using Apache Bench

```bash
# Test chat endpoint
ab -n 100 -c 10 -p chat_payload.json -T application/json http://localhost:8000/api/chat
```

### Using Locust

Create `locustfile.py`:

```python
from locust import HttpUser, task, between

class ChatBotUser(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def send_message(self):
        self.client.post("/api/chat", json={
            "message": "What is NPA?",
            "session_id": None
        })
```

Run:
```bash
locust -f locustfile.py
```

## Security Testing

### Test Case 16: API Key Validation
**Action:** Send request to ERP without API key

**Expected:**
- 401 Unauthorized error

### Test Case 17: SQL Injection
**Action:** Try SQL injection in chat message

**Expected:**
- Input sanitized
- No database errors

### Test Case 18: XSS Prevention
**Action:** Send message with `<script>alert('xss')</script>`

**Expected:**
- Script not executed
- Text displayed safely

## Accessibility Testing

- [ ] Keyboard navigation works
- [ ] Screen reader compatible
- [ ] Sufficient color contrast
- [ ] Text is readable
- [ ] Focus indicators visible

## Browser Compatibility

Test on:
- [ ] Chrome (latest)
- [ ] Firefox (latest)
- [ ] Safari (latest)
- [ ] Edge (latest)

## Test Data

### Sample Permit Applications

**Valid Application 1:**
```json
{
  "applicant_name": "John Doe",
  "company_name": "ABC Shipping Ltd",
  "email": "john@abcshipping.com",
  "phone": "+234-800-123-4567",
  "cargo_type": "Containerized goods",
  "vessel_name": "MV Ocean Star",
  "expected_arrival_date": "2024-12-15",
  "port_location": "Lagos Port Complex",
  "additional_info": "Urgent shipment"
}
```

**Valid Application 2:**
```json
{
  "applicant_name": "Jane Smith",
  "company_name": "XYZ Logistics",
  "email": "jane@xyzlogistics.com",
  "phone": "+234-800-987-6543",
  "cargo_type": "Bulk cargo",
  "vessel_name": "MV Atlantic Wave",
  "expected_arrival_date": "2024-12-20",
  "port_location": "Port Harcourt",
  "additional_info": "Temperature controlled"
}
```

## Bug Reporting Template

When you find a bug, report it with:

```markdown
**Bug Title:** [Brief description]

**Severity:** Critical / High / Medium / Low

**Steps to Reproduce:**
1. Step 1
2. Step 2
3. Step 3

**Expected Behavior:**
What should happen

**Actual Behavior:**
What actually happens

**Screenshots:**
[Attach if applicable]

**Environment:**
- OS: Windows 11
- Browser: Chrome 120
- Backend version: 1.0.0

**Additional Notes:**
Any other relevant information
```

## Test Results Log

| Test Case | Status | Date | Notes |
|-----------|--------|------|-------|
| TC1: General Info | ✅ Pass | 2024-01-15 | Response accurate |
| TC2: Port Services | ✅ Pass | 2024-01-15 | All services listed |
| TC4: Permit Flow | ✅ Pass | 2024-01-15 | Complete workflow works |
| TC5: ERP Submission | ✅ Pass | 2024-01-15 | Data received correctly |

## Continuous Testing

### Pre-Deployment Checklist

Before deploying to production:

- [ ] All manual tests pass
- [ ] No critical bugs
- [ ] Performance acceptable
- [ ] Security tests pass
- [ ] Documentation updated
- [ ] Backup created
- [ ] Rollback plan ready

### Monitoring in Production

Set up alerts for:
- API response time > 5s
- Error rate > 5%
- Server CPU > 80%
- Memory usage > 90%

## Conclusion

Regular testing ensures the chatbot remains reliable and provides a good user experience. Run these tests:
- Before each deployment
- After major changes
- Weekly in production
- After dependency updates

For automated testing setup, see the testing framework documentation.
