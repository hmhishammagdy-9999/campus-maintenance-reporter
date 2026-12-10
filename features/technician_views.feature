Feature: See who is fixing a ticket and my assigned work
  As a reporter I want to see who is assigned to my ticket, and as a
  technician I want to see only the tickets assigned to me.

  Scenario: A reporter sees the technician assigned to his ticket
    Given a ticket "Broken light" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "mohamed_osama"
    When I open ticket "Broken light"
    Then I see the message "ahmed_ehab"

  Scenario: A technician sees his assigned ticket in his list
    Given a ticket "Broken light" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "ahmed_ehab"
    Then my ticket list shows "Broken light"

  Scenario: Another technician does not see the ticket in his list
    Given a ticket "Broken light" is assigned to "ahmed_ehab" with status "Assigned"
    And I am logged in as "hisham"
    When I open the ticket list
    Then the ticket list does not show "Broken light"
