  # Added for this check: boot loader device, serial console to drive the machine, one ordinary account.
  boot.loader.grub.device = "/dev/vda";
  boot.kernelParams = [ "console=ttyS0,115200n8" ];
  users.users.user = {
    isNormalUser = true;
    group = "users";
    extraGroups = [ "wheel" ];
    initialPassword = "cal-test";
  };
