#include <stdio.h>

int main()
{
  long firstNumber;
  printf("Enter a number: ");
  scanf("%d", &firstNumber);

  long secondNumber;
  printf("Enter a second number: ");
  scanf("%d", &secondNumber);

  char action;
  printf("Enter an action (* or / or + or -): ");
  scanf("%c", &action);

  printf("%c", action);

  return 0;
}