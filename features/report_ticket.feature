Feature: Report a maintenance problem
  As a student I want to report a broken facility so that it gets fixed.

  Scenario: A reporter submits a valid ticket
    Given I am logged in as "mohamed_osama"
    When I report a ticket titled "Broken light" in category "Electrical" in building "Main Building" room "B204"
    Then I see the message "Ticket created."
    And my ticket list shows "Broken light"

  Scenario Outline: A reporter submits invalid data
    Given I am logged in as "mohamed_osama"
    When I report a ticket titled "<title>" in category "<category>" in building "<building>" room "<room>"
    Then I see the message "<message>"

    Examples:
      | title        | category   | building | room | message                              |
      | Hi           | Plumbing   | Library  | B204 | Title must be at least 5 characters. |
      | Leaking tap  | Magic      | Library  | B204 | Please choose a valid category.      |

  Scenario: A reporter submits a ticket without a building
    Given I am logged in as "mohamed_osama"
    When I report a ticket titled "Leaking tap" in category "Plumbing" without a building
    Then I see the message "Building is required."

  Scenario: A reporter submits a ticket without a room
    Given I am logged in as "mohamed_osama"
    When I report a ticket titled "Leaking tap" in category "Plumbing" without a room
    Then I see the message "Room is required."
