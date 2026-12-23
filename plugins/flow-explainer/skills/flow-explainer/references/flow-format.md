# flow.json

All fields are required unless marked optional.

```json
{
  "title": "Leave request flow",
  "search": "Interactive walkthrough of leave requests for employees and managers. Two or three plain sentences on what the page shows.",
  "heading": "From request to approved leave",
  "intro": "The employee asks, the manager decides. Follow one sample request.",
  "system": "Odoo",
  "facts": [["Sample employee", "Employee A"], ["Leave", "3 days"]],
  "note": "Screens are from the test system, 5 March 2027. The data is a sample.",
  "rules_title": "The same rules every time",
  "rules": [["System approves alone", "Never"], ["Decision", "Saved with name and time"]],
  "steps": [
    {
      "id": "ask",
      "name": "Ask for leave",
      "stops": [
        {
          "stop": "Start", "icon": "start",
          "who": "Employee",
          "title": "Clicks New",
          "text": "Choose the leave type and the dates.",
          "where": "Time Off > My Time Off > New",
          "img": "ask-1", "shot": "screenshot-12.png", "crop": [0, 0, 1100, 420],
          "alt": "New leave request with type and dates",
          "ready": true, "status": "Ready",
          "next": "Send the request"
        },
        {
          "stop": "Person decides", "icon": "person",
          "who": "Manager",
          "title": "Is the leave possible?",
          "text": "Only the employee's manager can decide.",
          "where": "Time Off > Management > open the request",
          "img": "ask-2", "shot": "screenshot-13.png",
          "alt": "Request with Approve and Refuse buttons",
          "ready": true, "status": "Ready"
        }
      ],
      "outcomes": [
        {
          "button": "Approve",
          "title": "The days are booked",
          "text": "The employee gets a message.",
          "where": "Time Off > My Time Off",
          "img": "ask-ok", "shot": "screenshot-14.png",
          "alt": "Approved request in the calendar",
          "ready": true, "status": "Ready"
        },
        {
          "button": "Refuse",
          "title": "The request closes",
          "text": "No days are taken.",
          "where": "Time Off > My Time Off",
          "img": "ask-no", "shot": "screenshot-15.png",
          "alt": "Refused request",
          "ready": true, "status": "Ready"
        }
      ]
    }
  ]
}
```

| Field | Notes |
|---|---|
| `icon` | `start`, `ai`, `person`, `add`, `result` |
| `shot` | File in the screenshots folder. Several entries may use the same shot with different crops |
| `img` | Name of the finished picture: small letters, digits and hyphens. Use one name per picture |
| `crop` | Optional: `[left, top, right, bottom]` in pixels |
| `next` | Optional button text to the following stop. Default "Next" |
| `back` | Optional, on a step: text of the button that returns from an outcome. Default "Decide again"; use "See the other case" when nobody decides |
| `facts`, `rules` | Up to 4 pairs each: `[label, value]`. Keep values under about 25 characters |
| `lang`, `dir`, `labels` | Optional, for another language. `"lang": "ar", "dir": "rtl"`, and `labels` with any of: `where`, `today`, `enlarge`, `close`, `next`, `next_step`, `again`, `restart`, `outcome`, `result`, `screenshot` |

Step numbers are added by the page, so leave them out of `name`.
