import { cva, type VariantProps } from 'class-variance-authority'

export const buttonVariants = cva(
  'inline-flex shrink-0 select-none items-center justify-center gap-2.5 whitespace-nowrap rounded-md border-[1.5px] border-primary text-ui-small font-semibold no-underline transition-colors disabled:border-border disabled:bg-neutral disabled:text-muted-foreground [&_svg]:size-icon [&_svg]:shrink-0',
  {
    variants: {
      variant: {
        primary:   'bg-primary text-primary-foreground hover:bg-primary-hover',
        secondary: 'bg-card text-primary hover:bg-accent',
      },
      size: {
        default: 'h-control px-4.5',
        small:   'h-control-sm px-4',
        square:  'size-control p-0',
      },
    },
    defaultVariants: { variant: 'primary', size: 'default' },
  },
)

export type ButtonVariants = VariantProps<typeof buttonVariants>
