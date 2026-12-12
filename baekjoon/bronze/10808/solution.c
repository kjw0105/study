#include <stdio.h>

int main() {
    char S[101];
    char alphabet[26] = {0};
    scanf("%100s", S);
    for(int i=0; i<26; i++){
        alphabet[i]='a'+i;
    }
    for(int i=0; i<26; i++){
        int found=0;
        for (int j=0; S[j]!='\0'; j++){
            if(S[j]==alphabet[i]){
                found++;
            }
        }
        printf("%d ", found);
    }
}
