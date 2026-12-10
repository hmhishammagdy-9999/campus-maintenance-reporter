Feature: Self-registration for new reporters

  Scenario: A new visitor registers as a reporter and reports a problem
    When I register a new reporter account "new_student"
    Then I see the message "Welcome, new_student"
    When I report a ticket titled "Dorm light broken" in category "Electrical" in building "Dorm A" room "12"
    Then my ticket list shows "Dorm light broken"

  Scenario: A taken username cannot be registered again
    When I register a new reporter account "mahmoud"
    Then I see the message "That username is already taken."
