Feature: Supervised owner login smoke check

  @EVA-TC0101
  Scenario: Owner signs in and reaches the academy dashboard
    Given the approved academy login form is ready
    When the synthetic owner submits the credentials once
    Then the login redirects to the expected academy teacher dashboard
