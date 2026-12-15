@M02
Feature: M02 Authentication and Session
  The fixed Madhavi's Academy tenant is the only target for this functional pilot.

  @EVA-TC0106 @client_validation
  Scenario: Both login fields are required
    Given the tenant login page is open
    When the user submits email "<blank>" and password "<blank>"
    Then the exact count of "This field is required." is 2
    And the login page is displayed and the dashboard is not displayed

  @EVA-TC0106 @client_validation
  Scenario: Email is required
    Given the tenant login page is open
    When the user submits email "<blank>" and password "synthetic-placeholder"
    Then the exact count of "This field is required." is 1
    And the login page is displayed and the dashboard is not displayed

  @EVA-TC0106 @client_validation
  Scenario: Password is required
    Given the tenant login page is open
    When the user submits email "qa-user@example.invalid" and password "<blank>"
    Then the exact count of "This field is required." is 1
    And the login page is displayed and the dashboard is not displayed

  @EVA-TC0106 @client_validation
  Scenario: Email format is validated
    Given the tenant login page is open
    When the user submits email "abc123" and password "synthetic-placeholder"
    Then the exact count of "Invalid email address." is 1
    And the login page is displayed and the dashboard is not displayed

  @EVA-TC0104 @writes_ok @auth_negative
  Scenario: Reject an incorrect password with a generic response
    Given the tenant login page is open
    When the user submits email "<registered-email>" and password "<invalid-password>"
    Then the exact count of "Invalid email or password. Please try again." is 1
    When the user refreshes the page
    Then the login page is displayed and the dashboard is not displayed
    And the exact count of "Invalid email or password. Please try again." is 1

  @EVA-TC0105 @writes_ok @unregistered_identity
  Scenario: Reject an unregistered email with the same generic response
    Given the tenant login page is open
    When the user submits email "<unregistered-email>" and password "<invalid-password>"
    Then the login page is displayed and the dashboard is not displayed
    And the exact count of "Invalid email or password. Please try again." is 1
