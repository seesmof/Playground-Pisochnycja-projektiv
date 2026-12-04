#include <stdio.h>

int main()
{
  long firstNumber;
  printf("Enter your first number: ");
  scanf("%d", &firstNumber);

  long secondNumber;
  printf("Enter your second number: ");
  scanf("%d", &secondNumber);

  char symbol;
  printf("Enter an action: ");
  scanf(" %c", &symbol);

  long result;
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
      printf("Cannot divide by zero");
    else
    {
      result = firstNumber / secondNumber;
    }
    break;
  case '*':
    result = firstNumber * secondNumber;
    break;
  default:
    break;
  }
  printf("The result is: %d", result);

  return 0;
}