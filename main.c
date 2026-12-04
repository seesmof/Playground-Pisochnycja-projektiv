#include <stdio.h>
#include <stdbool.h>

int main()
{
  long result;
  bool isFailed = false;

  long firstNumber;
  printf("Enter your first number: ");
  scanf("%d", &firstNumber);

  long secondNumber;
  printf("Enter your second number: ");
  scanf("%d", &secondNumber);

  char symbol;
  printf("Enter an action: ");
  scanf(" %c", &symbol);

  switch (symbol)
  {
  case '+':
    result = firstNumber + secondNumber;
    break;
  case '-':
    result = firstNumber - secondNumber;
    break;
  case '/':
    if (secondNumber == 0)
    {
      printf("Cannot divide by zero");
      isFailed = true;
      break;
    }
    else
    {
      result = firstNumber / secondNumber;
      break;
    }
  case '*':
    result = firstNumber * secondNumber;
    break;
  default:
    break;
  }
  if (!isFailed)
  {
    printf("The result is: %d", result);
  }

  return 0;
}