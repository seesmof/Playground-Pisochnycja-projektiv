#include <stdio.h>

int main()
{
  int input = 0;
  printf("Please provide a number: ");
  scanf("%d", &input);

  switch (input)
  {
  case 1:
    printf("It's a one\n");
    break;
  case 2:
    printf("It's a two\n");
    break;
  case 3:
    printf("It's a three\n");
    break;
  default:
    printf("It's something else\n");
    break;
  }

  return 0;
}