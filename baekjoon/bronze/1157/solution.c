#include <stdio.h>
#include <string.h>

int main() {
    char word[1000001];
    int alphabet[26] = {0};
    scanf("%1000000s", word);
    int len = strlen(word);
    int max = 0;
    int idx = 0;
    for (int i = 0; i < len; i++) {
        if (word[i] < 'a') {
            word[i] += 32;
        }
        alphabet[word[i] - 'a']++;
    }
    for (int i = 0; i < 26; i++) {
        if (max < alphabet[i]) {
            max = alphabet[i];
            idx = i;
        } else if (max == alphabet[i]) {
            idx = -2;
        }
    }
    printf("%c", 'A' + idx);
}
