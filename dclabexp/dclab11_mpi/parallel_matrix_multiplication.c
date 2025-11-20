#include <stdio.h>
#include <stdlib.h>
#include <mpi.h>

#define N 4     // Matrix dimension (4x4)

int main(int argc, char* argv[]) {
    int rank, size;
    int A[N][N], B[N][N], C[N][N];
    int local_A[N][N], local_C[N][N];

    MPI_Init(&argc, &argv);           
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    int rows_per_process = N / size;

    // Root process initializes matrices A and B
    if (rank == 0) {
        printf("Matrix A:\n");
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                A[i][j] = rand() % 10;
                printf("%d ", A[i][j]);
            }
            printf("\n");
        }

        printf("\nMatrix B:\n");
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                B[i][j] = rand() % 10;
                printf("%d ", B[i][j]);
            }
            printf("\n");
        }
    }

    // Step 1: Broadcast matrix B to all processes
    MPI_Bcast(B, N*N, MPI_INT, 0, MPI_COMM_WORLD);

    // Step 2: Scatter rows of matrix A
    MPI_Scatter(A, rows_per_process * N, MPI_INT, 
                local_A, rows_per_process * N, MPI_INT, 
                0, MPI_COMM_WORLD);

    // Step 3: Local computation (each process multiplies its rows)
    for (int i = 0; i < rows_per_process; i++) {
        for (int j = 0; j < N; j++) {
            local_C[i][j] = 0;
            for (int k = 0; k < N; k++) {
                local_C[i][j] += local_A[i][k] * B[k][j];
            }
        }
    }

    // Step 4: Gather all local results into final matrix C
    MPI_Gather(local_C, rows_per_process * N, MPI_INT,
               C, rows_per_process * N, MPI_INT,
               0, MPI_COMM_WORLD);

    // Step 5: Root process prints result
    if (rank == 0) {
        printf("\nResultant Matrix C = A × B:\n");
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                printf("%d ", C[i][j]);
            }
            printf("\n");
        }
    }

    MPI_Finalize();
    return 0;
}
