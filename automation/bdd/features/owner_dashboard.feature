Feature: Owner dashboard after successful login

  @EVA-TC0101
  Scenario: Owner reaches the current academy dashboard
    Given an owner associated with the academy opens its login page
    When the owner signs in once with valid credentials
    Then the authenticated dashboard belongs to that academy
    And the owner sees enabled Academy Settings and the expected teacher profile
    And all displayed totals match current records for that academy alone
