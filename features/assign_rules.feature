Feature: Assignment rules and priority order
  As a dispatcher I want assignment restricted to technicians and urgent
  tickets listed first, so that work goes to the right person in the
  right order.

  Scenario: A ticket cannot be assigned to a reporter
    Given a new ticket "Broken light" exists
    And I am logged in as "mahmoud"
    When I assign ticket "Broken light" to "mohamed_osama"
    Then I see the message "A ticket can only be assigned to a technician."
    And ticket "Broken light" has status "New"

  Scenario: Urgent tickets are listed before normal ones
    Given a new ticket "Broken light" exists
    And an urgent ticket "Broken projector" was reported 0 hours ago
    And I am logged in as "mahmoud"
    When I open the ticket list
    Then the ticket list shows "Broken projector" before "Broken light"
