@bdd
Feature: User can manage notes

  Scenario: Creating notes with different categories
    Given I am on the notes app page
    When I create the following notes:
      | category | title                    | description           |
      | Personal | BDD_TEST_NOTE_personal   | A personal test note  |
      | Work     | BDD_TEST_NOTE_work       | A work test note      |
      | Home     | BDD_TEST_NOTE_home       | A home test note      |
    Then I should see all 3 notes on the page

  Scenario: Marking a note as completed
    Given I am on the notes app page
    And I create a note titled "COMPLETE_TEST_NOTE"
    When I click the checkbox of the created note
    Then I should see the note marked as completed

  Scenario: Deleting a note
    Given I am on the notes app page
    And I create a note titled "DELETE_TEST_NOTE"
    When I delete the created note
    Then I should not see the created note on the page

  Scenario: Searching for a note
    Given I am on the notes app page
    And I create two notes titled "SEARCH_MATCH_NOTE" and "SEARCH_NOMATCH_NOTE"
    When I search for "SEARCH_MATCH"
    Then I should see "SEARCH_MATCH_NOTE"
    And I should not see "SEARCH_NOMATCH_NOTE"