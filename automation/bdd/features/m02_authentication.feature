@M02
Feature: M02 Authentication and Session
  The fixed Madhavi's Academy tenant is the only target for this functional pilot.

  @EVA-TC0106 @client_validation
  Scenario: Both login fields are required
    Given the tenant login page is open
    When the user submits email "<blank>" and password "<blank>"
    Then the exact count of "This field is required." is 2

  @EVA-TC0106 @client_validation
  Scenario: Email is required
    Given the tenant login page is open
    When the user submits email "<blank>" and password "synthetic-placeholder"
    Then the exact count of "This field is required." is 1

  @EVA-TC0106 @client_validation
  Scenario: Password is required
    Given the tenant login page is open
    When the user submits email "qa-user@example.invalid" and password "<blank>"
    Then the exact count of "This field is required." is 1

  @EVA-TC0106 @client_validation
  Scenario: Email format is validated
    Given the tenant login page is open
    When the user submits email "abc123" and password "synthetic-placeholder"
    Then the exact count of "Invalid email address." is 1
