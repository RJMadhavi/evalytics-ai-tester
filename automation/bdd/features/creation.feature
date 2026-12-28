Feature: Owners create records in their current academy

  @EVA-TC1801
  Scenario Outline: Create a named subject
    Given an authorized owner opens the Teacher Dashboard for a <state> academy
    When the owner starts subject creation via "<entry>"
    And the owner saves a uniquely named subject with a description and two topics on separate lines
    Then the academy lists the new subject exactly once after reload
    And the dashboard no longer offers first subject creation

    Examples:
      | state     | entry                |
      | populated | Main menu > Subjects |
      | populated | New Subject          |
      | new       | Create First Subject |

  @EVA-TC0307
  Scenario: Create a batch
    Given an authorized owner is on Batch Management
    When the owner chooses "New Batch" and saves a uniquely named batch
    Then the academy lists the new batch exactly once after reload
