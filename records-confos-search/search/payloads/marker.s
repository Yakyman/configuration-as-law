# SPDX-License-Identifier: MIT
# x86-64 static marker: create argv[1], never invoke a shell or another program.
.global _start
.text
_start:
    cmpq $2, (%rsp)
    jne bad
    movq 16(%rsp), %rdi
    movq $2, %rax
    movq $577, %rsi
    movq $384, %rdx
    syscall
    testq %rax, %rax
    js bad
    movq %rax, %rdi
    movq $3, %rax
    syscall
    xorq %rdi, %rdi
    jmp done
bad:
    movq $3, %rdi
done:
    movq $60, %rax
    syscall
.section .note.GNU-stack,"",@progbits
