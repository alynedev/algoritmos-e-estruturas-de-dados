// Usar números pequenos (como 1e-9) em vez de "==" para comparar floats.
#include <bits/stdc++.h>

using namespace std;

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    double x = 0.3 * 3 + 0.1;
    cout << fixed << setprecision(20) << x << "\n";

    if (abs(x - 1.0) < 1e-9) {
        cout << "x é praticamente igual a 1." << "\n";
    }

    return 0;
}