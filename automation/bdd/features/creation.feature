Feature: Owners create records in their current academy

  @EVA-TC1801
  Scenario: Create a named subject
    Given an authorized owner is on the Teacher Dashboard
    When the owner chooses "New Subject" and saves a uniquely named subject
    Then the academy lists the new subject exactly once after reload

  @EVA-TC0307
  Scenario: Create a batch
    Given an authorized owner is on Batch Management
    When the owner chooses "New Batch" and saves a uniquely named batch
    Then the academy lists the new batch exactly once after reload
