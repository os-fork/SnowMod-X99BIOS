; Minimal __chkstk for x64 UEFI MSVC builds (ml64 syntax).

.CODE

__chkstk PROC
    push    rcx
    push    rax
    lea     rcx, [rsp+18h]
probe_loop:
    cmp     rax, 1000h
    jb      probe_done
    sub     rcx, 1000h
    or      qword ptr [rcx], 0
    sub     rax, 1000h
    jmp     probe_loop
probe_done:
    pop     rax
    pop     rcx
    ret
__chkstk ENDP

END
