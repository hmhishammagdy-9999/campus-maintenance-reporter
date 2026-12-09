Feature: Assign a ticket to a technician
  As a dispatcher I want to assign a ticket to one technician so that someone owns the fix.

  Scenario: Dispatcher assigns a new ticket
    Given a new ticket "Broken light" exists
    And I am logged in as "mahmoud"
    When I assign ticket "Broken light" to "ahmed_ehab"
    Then ticket "Broken light" has status "Assigned"
    And ticket "Broken light" is assigned to "ahmed_ehab"

  Scenario: An already assigned ticket cannot be assigned again
    Given a ticket "Leaking tap" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "mahmoud"
    When I assign ticket "Leaking tap" to "hisham"
    Then I see the message "Only New tickets can be assigned"
    And ticket "Leaking tap" is assigned to "ahmed_ehab"
