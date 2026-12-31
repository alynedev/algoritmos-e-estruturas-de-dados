#include <bits/stdc++.h>

using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;
    vector<int> vet(n);

    for (int i = 0; i < n; i++) {
        cin >> vet[i];
    }

    for (int i = 0; i < n; i++) {
        cout << vet[i] << (i + 1 < n ? ", " : "\n");
    }

    return 0;
}