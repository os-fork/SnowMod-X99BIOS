/* ============================================================================
 * SnowModBrandDxe.c - Generic UEFI DXE branding driver for SnowMod-X99BIOS
 *
 * At ReadyToBoot, updates existing SMBIOS tables via EFI_SMBIOS_PROTOCOL:
 *   - Type 0 (BIOS Info):    Vendor / Version / Release Date
 *   - Type 1 (System Info):  Product / Version
 *   - Type 2 (Baseboard):    Version only (preserves HUANANZHI / X99-F8D)
 *   - Type 11 (OEM Strings): Updates first existing record (or adds one)
 * ==========================================================================*/

#define BRAND_VENDOR      "SnowMod-X99BIOS (AMI)"
#define BRAND_TAG         "SnowMod-F8D-V2.1"
#define BRAND_BIOS_DATE   "12/11/2026"
#define BRAND_SYS_PRODUCT "X99-F8D V2.0 (SnowMod-X99BIOS)"
#define BRAND_BB_VERSION  "V2.0 / SnowMod-F8D-V2.1"
#define BRAND_OEM_STRING  "SnowMod-X99BIOS | Build: SnowMod-F8D-V2.1 | https://github.com/snow930/SnowMod-X99BIOS"

typedef unsigned long long u64;
typedef unsigned int       u32;
typedef unsigned short     u16;
typedef unsigned char      u8;
typedef unsigned long long uptr;
typedef u64                efi_status_t;

#define EFIAPI             __cdecl
#define EFI_SUCCESS        0ULL
#define EFI_LOAD_ERROR     1ULL
#define TPL_CALLBACK       8ULL
#define EVT_NOTIFY_SIGNAL  0x00000200U
#define SMBIOS_HANDLE_PI_RESERVED ((u16)0xFFFEU)

typedef struct { u32 a; u16 b; u16 c; u8 d[8]; } efi_guid_t;

static const efi_guid_t gEfiSmbiosProtocolGuid = {
    0x03583FF6U, 0xCB36U, 0x4940U, { 0x94,0x7E,0xB9,0xB3,0x9F,0x4A,0xFA,0xF7 }
};

static const efi_guid_t gReadyToBootGuid = {
    0x7CE88FB3U, 0x4BD7U, 0x4679U, { 0x87,0xA8,0xA8,0xD8,0xDE,0xE5,0x0D,0x2B }
};

static const efi_guid_t * volatile const gGuidTable[2] = {
    &gEfiSmbiosProtocolGuid,
    &gReadyToBootGuid
};

typedef struct {
    u64 Signature; u32 Revision; u32 HeaderSize; u32 Crc32; u32 Reserved;
} table_header_t;

typedef struct {
    table_header_t Hdr;
    void *RaiseTPL; void *RestoreTPL; void *AllocatePages; void *FreePages;
    void *GetMemoryMap; void *AllocatePool; void *FreePool;
    efi_status_t (EFIAPI *CreateEvent)(u32, uptr, void *, void *, void **);
    void *SetTimer; void *WaitForEvent; void *SignalEvent;
    efi_status_t (EFIAPI *CloseEvent)(void *);
    void *CheckEvent; void *InstallProtocolInterface; void *ReinstallProtocolInterface;
    void *UninstallProtocolInterface; void *HandleProtocol; void *Reserved;
    efi_status_t (EFIAPI *RegisterProtocolNotify)(const efi_guid_t *, void *, void **);
    void *LocateHandle; void *LocateDevicePath; void *InstallConfigurationTable;
    void *LoadImage; void *StartImage; void *Exit; void *UnloadImage;
    void *ExitBootServices; void *GetNextMonotonicCount; void *Stall; void *SetWatchdogTimer;
    void *ConnectController; void *DisconnectController; void *OpenProtocol; void *CloseProtocol;
    void *OpenProtocolInformation; void *ProtocolsPerHandle; void *LocateHandleBuffer;
    efi_status_t (EFIAPI *LocateProtocol)(const efi_guid_t *, void *, void **);
    void *InstallMultipleProtocolInterfaces; void *UninstallMultipleProtocolInterfaces;
    void *CalculateCrc32; void *CopyMem; void *SetMem;
    efi_status_t (EFIAPI *CreateEventEx)(u32, uptr, void *, const void *,
                                         const efi_guid_t *, void **);
} boot_services_t;

typedef struct {
    table_header_t Hdr;
    u16 *FirmwareVendor;
    u32  FirmwareRevision;
    void *ConsoleInHandle; void *ConIn;
    void *ConsoleOutHandle; void *ConOut;
    void *StandardErrorHandle; void *StdErr;
    void *RuntimeServices;
    boot_services_t *BootServices;
} system_table_t;

typedef struct {
    u8  Type;
    u8  Length;
    u16 Handle;
} __attribute__((packed)) smbios_table_header_t;

typedef struct smbios_protocol_s smbios_protocol_t;
typedef efi_status_t (EFIAPI *smbios_add_fn)(
    const smbios_protocol_t *This, void *ProducerHandle,
    u16 *SmbiosHandle, smbios_table_header_t *Record);
typedef efi_status_t (EFIAPI *smbios_update_str_fn)(
    const smbios_protocol_t *This, u16 *SmbiosHandle,
    uptr *StringNumber, const char *String);
typedef efi_status_t (EFIAPI *smbios_get_next_fn)(
    const smbios_protocol_t *This, u16 *SmbiosHandle, u8 *Type,
    smbios_table_header_t **Record, void **ProducerHandle);

struct smbios_protocol_s {
    smbios_add_fn        Add;
    smbios_update_str_fn UpdateString;
    void                *Remove;
    smbios_get_next_fn   GetNext;
    u8                   MajorVersion;
    u8                   MinorVersion;
};

#pragma pack(push, 1)
typedef struct {
    u8   Type;
    u8   Length;
    u16  Handle;
    u8   StringCount;
    char Strings[sizeof(BRAND_OEM_STRING) + 2];
} type11_record_t;
#pragma pack(pop)

static const type11_record_t gFallbackType11 = {
    11, 5, SMBIOS_HANDLE_PI_RESERVED, 1, BRAND_OEM_STRING "\0"
};

static boot_services_t *gBS = 0;
static u8 gApplied = 0;

static efi_status_t UpdateFirstRecordString(
    smbios_protocol_t *smbios, u8 target_type, uptr str_num, const char *text)
{
    u16 handle = SMBIOS_HANDLE_PI_RESERVED;
    u8 type = target_type;
    smbios_table_header_t *rec = 0;
    efi_status_t st = smbios->GetNext(smbios, &handle, &type, &rec, 0);
    if (st != EFI_SUCCESS || handle == SMBIOS_HANDLE_PI_RESERVED) {
        return st ? st : 1ULL;
    }
    return smbios->UpdateString(smbios, &handle, &str_num, text);
}

static void ApplyBranding(void)
{
    smbios_protocol_t *smbios = 0;
    efi_status_t st;

    if (gApplied || !gBS || !gBS->LocateProtocol) return;
    st = gBS->LocateProtocol(gGuidTable[0], 0, (void **)&smbios);
    if (st != EFI_SUCCESS || !smbios || !smbios->GetNext || !smbios->UpdateString) return;

    UpdateFirstRecordString(smbios, 0, 1, BRAND_VENDOR);
    UpdateFirstRecordString(smbios, 0, 2, BRAND_TAG);
    UpdateFirstRecordString(smbios, 0, 3, BRAND_BIOS_DATE);

    UpdateFirstRecordString(smbios, 1, 2, BRAND_SYS_PRODUCT);
    UpdateFirstRecordString(smbios, 1, 3, BRAND_TAG);

    UpdateFirstRecordString(smbios, 2, 3, BRAND_BB_VERSION);

    if (UpdateFirstRecordString(smbios, 11, 1, BRAND_OEM_STRING) != EFI_SUCCESS && smbios->Add) {
        u16 h = SMBIOS_HANDLE_PI_RESERVED;
        smbios->Add(smbios, 0, &h, (smbios_table_header_t *)&gFallbackType11);
    }

    gApplied = 1;
}

static void EFIAPI OnReadyToBoot(void *Event, void *Context)
{
    (void)Event;
    (void)Context;
    ApplyBranding();
}

efi_status_t EFIAPI EfiDriverEntry(void *ImageHandle, system_table_t *SystemTable)
{
    void *rtb_event = 0;
    (void)ImageHandle;

    if (!SystemTable || !SystemTable->BootServices) return EFI_LOAD_ERROR;
    gBS = SystemTable->BootServices;

    if (gBS->CreateEventEx) {
        gBS->CreateEventEx(
            EVT_NOTIFY_SIGNAL,
            TPL_CALLBACK,
            (void *)OnReadyToBoot,
            0,
            gGuidTable[1],
            &rtb_event
        );
    }
    return EFI_SUCCESS;
}
