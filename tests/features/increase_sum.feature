Feature: Increase sum by a given ammount
    As a user of the API,
    I want to be able to add an number,
    so that I can change the cumulative sum.
    
    Scenario: Successfully add a positive number
        Given the API has a cumulative sum of 0
        When the user sends a POST request with the value of 1 to add to the cumulative sum
        Then the response status code should be 200
        And the response should contain the updated cumulative sum: 1

    Scenario: Successfully add a negative number
        Given the API has a cumulative sum of 0
        When the user sends a POST request with the value of -1 to add to the cumulative sum
        Then the response status code should be 200
        And the response should contain the updated cumulative sum: -1

    Scenario: Attempt to add a non number
        Given the API has a cumulative sum of 0
        When the user sends a POST request with the value of 'none' to add to the cumulative sum
        Then the response status code should be 400
        And the response should contain a "bad request" error message
        And the cumulative sum should be unchanged: 0

