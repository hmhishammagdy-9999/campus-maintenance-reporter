Feature: Log in and protect my tickets
  As a reporter I want to log in and keep my tickets private,
  so that only I can see and open them.

  Scenario: A reporter logs in and sees his own ticket in his list
    Given a new ticket "Broken light" exists
    And I am logged in as "mohamed_osama"
    Then my ticket list shows "Broken light"

  Scenario: A reporter does not see another reporter's ticket in his list
    Given a new ticket "Broken light" exists
    And I am logged in as "mahmoud_ashour"
    When I open the ticket list
    Then the ticket list does not show "Broken light"

  Scenario: A reporter opens his own ticket and sees its status
    Given a new ticket "Broken light" exists
    And I am logged in as "mohamed_osama"
    When I open ticket "Broken light"
    Then I see the message "Broken light"
    And I see the message "New"

  Scenario: Another reporter is blocked from opening my ticket
    Given a new ticket "Broken light" exists
    And I am logged in as "mahmoud_ashour"
    When I open ticket "Broken light"
    Then I am blocked with status 403
