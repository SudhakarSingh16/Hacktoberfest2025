#include <stdio.h>
#define MAX 5  

int stack[MAX];
int top = -1;

void push(int num) {
    if (top == MAX - 1) {
        printf("Stack Overflow! Cannot add more elements.\n");
    } else {
        top++;
        stack[top] = num;
        printf("%d has been added to the stack.\n", num);
    }
}

// function to display the stack
void display() {
    if (top == -1) {
        printf("Stack is empty.\n");
    } else {
        printf("Current Stack: ");
        for (int i = 0; i <= top; i++) {
            printf("%d ", stack[i]);
        }
        printf("\n");
    }
}

int main() {
    int num;

    printf("Enter a number to add to the stack: ");
    scanf("%d", &num);

    push(num);      // add number to stack
    display();      // show updated stack

    return 0;
}
