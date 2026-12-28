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

  @EVA-TC0401
  Scenario: Draft a manual multiple choice question
    Given the shared owner login succeeded
    When the owner opens the synthetic subject question editor
    And fills a synthetic question and four distinct options
    Then the editor retains the question and ordered options without saving

  @EVA-TC0404
  Scenario: Select exactly one correct answer in a draft
    Given the synthetic question draft is open
    When the owner selects the correct answer after changing the selection
    Then only the correct option is selected

  @EVA-TC0405
  Scenario: Choose difficulty and section in a draft
    Given the synthetic question draft is open
    When the owner cycles through the difficulty levels and selects the synthetic section
    Then the section, difficulty and correct answer remain selected in the draft
