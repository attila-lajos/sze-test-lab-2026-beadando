Feature: Retrieve the cumulative sum
    As a user of the API,
    I want to be able to retrieve the cumulative sum,
    so that I can view the cumulative sum.
    
    Scenario: Successfully retrieve the cumulative sum
        Given the API has a cumulative sum of 0
        When the user sends a GET request
        Then the response status code should be 200
        And the response should contain the cumulative sum: 0

