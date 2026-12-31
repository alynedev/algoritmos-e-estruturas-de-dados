// Algoritmo de Kadane, o mais rápido para calcular a maior soma de subvetor (O(n))
#include <bits/stdc++.h>

using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    vector<int> vet = {-1, 2, 4, -3, 5, 2, -5, 2};
    int n = vet.size();
    int best = 0, sum = 0;
    int s = 0, i = 0, j = -1;

    for (int k = 0; k < n; k++) {
        if (sum < 0) {
            s = k;
        }
        sum = max(vet[k], sum + vet[k]);
        if (sum > best) {
            i = s;
            j = k;
        }
        best = max(best, sum);
    }

    cout << "Soma: " << best << "\n";
    cout << "Subvetor: ";
    for (int k = i; k <= j; k++) {
        cout << vet[k] << (k < j ? ", " : "\n");
    }

    return 0;
}