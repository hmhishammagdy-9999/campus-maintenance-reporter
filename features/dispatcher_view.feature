Feature: Dispatcher views all tickets
  As a dispatcher I want to see all tickets so that I can manage the workload.

  Scenario: Dispatcher sees a reporter's ticket in his list
    Given a new ticket "Broken light" exists
    And I am logged in as "mahmoud"
    When I open the ticket list
    Then my ticket list shows "Broken light"

  Scenario: Dispatcher sees tickets from two different reporters
    Given a new ticket "Broken light" exists
    And a ticket "Leaking tap" was reported by "mahmoud_ashour"
    And I am logged in as "mahmoud"
    When I open the ticket list
    Then my ticket list shows "Broken light"
    And my ticket list shows "Leaking tap"
