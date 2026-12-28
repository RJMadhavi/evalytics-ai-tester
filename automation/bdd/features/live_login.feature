Feature: Supervised owner login smoke check

  @EVA-TC0101
  Scenario: Owner signs in and reaches the academy dashboard
    Given the approved academy login form is ready
    When the synthetic owner submits the credentials once
    Then the login redirects to the expected academy teacher dashboard

  @EVA-TC1801
  Scenario: Inspect the new subject form without saving
    Given the shared owner login succeeded
    When the owner opens the new subject page
    Then the subject fields and save control are available

  @EVA-TC0307
  Scenario: Inspect batch management without creating a batch
    Given the shared owner login succeeded
    When the owner opens batch management
    Then New Batch is available

  @EVA-TC0201
  Scenario: Inspect owner dashboard navigation destinations
    Given the shared owner login succeeded
    Then dashboard markup links to Academy Settings, Subjects and Batches

  @EVA-TC1801
  Scenario: Prepare a named subject without saving
    Given the shared owner login succeeded
    When the owner opens the new subject page
    And the owner fills a synthetic subject draft with two topics
    Then the form retains the draft and targets the subject creation path

  @EVA-TC0307
  Scenario: Inspect the batch creation form without submitting
    Given the shared owner login succeeded
    When the owner opens batch management
    Then the page contains a batch creation form with a name field
