#include <stdio.h>
#include <string.h>

int main() {
    char word[101];
    char reword[101];
    scanf("%100s", word);
    int len = strlen(word);
    for (int i = len - 1; i >= 0; i--) {
        reword[i] = word[len - i - 1];
    }
    reword[len] = '\0';
    int count = 1;
    for (int i = 0; i < len; i++) {
        if (reword[i] != word[i]) {
            count = 0;
        }
    }
    printf("%d", count);
}
