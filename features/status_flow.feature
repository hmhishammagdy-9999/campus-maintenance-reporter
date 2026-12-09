Feature: Update the status of a ticket
  As the assigned technician I want to move my ticket forward until it is closed.

  Scenario: Technician starts work
    Given a ticket "Broken light" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "ahmed_ehab"
    When I change ticket "Broken light" to status "In Progress"
    Then ticket "Broken light" has status "In Progress"

  Scenario: Technician cannot skip a step
    Given a ticket "Broken light" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "ahmed_ehab"
    When I change ticket "Broken light" to status "Fixed"
    Then I see the message "Status cannot jump from Assigned to Fixed."
    And ticket "Broken light" has status "Assigned"

  Scenario: Another technician cannot change the status
    Given a ticket "Broken light" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "hisham"
    When I change ticket "Broken light" to status "In Progress"
    Then I see the message "Only the assigned technician can change the status."
