Feature: Priority and overdue tickets
  As a dispatcher I want urgent tickets handled first, and unassigned urgent
  tickets older than 2 hours flagged overdue so that nothing urgent is forgotten.

  Scenario: Dispatcher sets a ticket priority to Urgent
    Given a new ticket "Broken projector" exists
    And I am logged in as "mahmoud"
    When I set ticket "Broken projector" priority to "Urgent"
    Then I see the message "Priority set to Urgent"
    And ticket "Broken projector" has priority "Urgent"

  Scenario: An old unassigned urgent ticket is flagged overdue
    Given an urgent ticket "Broken projector" was reported 3 hours ago
    And I am logged in as "mahmoud"
    When I open the ticket list
    Then I see the message "OVERDUE"

  Scenario: A fresh urgent ticket is not overdue
    Given an urgent ticket "Broken projector" was reported 0 hours ago
    And I am logged in as "mahmoud"
    When I open the ticket list
    Then the ticket list does not show "OVERDUE"
