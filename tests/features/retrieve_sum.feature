Feature: Retrieve the commulative sum
    As a user of the API,
    I want to be able to retrieve the commulative sum,
    so that I can view the commulative sum.
    
    Scenario: Successfully retrieve the commulative sum
        Given the API has a commulative sum of 0
        When the user sends a GET request
        Then the response status code should be 200
        And the response should contain the commulative sum: 0

