Feature: Reporter filters his tickets by status
  As a reporter I want to filter my tickets by status
  so that I can quickly find the ones I am waiting on.

  Scenario: Reporter filters by Assigned status
    Given a new ticket "Broken light" exists
    And a ticket "Leaking tap" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "mohamed_osama"
    When I filter the ticket list by status "Assigned"
    Then the filtered list shows "Leaking tap"
    And the ticket list does not show "Broken light"

  Scenario: Reporter filters by New status
    Given a new ticket "Broken light" exists
    And a ticket "Leaking tap" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "mohamed_osama"
    When I filter the ticket list by status "New"
    Then the filtered list shows "Broken light"
    And the ticket list does not show "Leaking tap"
