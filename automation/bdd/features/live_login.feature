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
